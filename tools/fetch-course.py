"""Download the course (lesson + solution markdown, videos, captions) for offline use.

    python3 -I tools/fetch-course.py <cookies.txt> [--pages-only] [--height 720]
    python3 -I tools/fetch-course.py --rebuild-transcripts

<cookies.txt> is a Netscape cookie file holding a signed-in aihero.dev session
(see schema/AGENTS.md, "Refreshing the download"). Safe to rerun: existing
markdown and videos are skipped.

Writes, relative to the wiki root:
  raw/lessons/<NN-section>/NN - Title[ - Lecture|Solution].md
  raw/transcripts/<NN-section>/NN-slug[-solution].txt   (from Mux captions)
  videos/<NN-section>/NN-slug[-solution].mp4            (git-ignored)
  raw/course-manifest.json
"""
import glob, http.cookiejar, json, os, re, subprocess, sys, time, urllib.error, urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = "https://www.aihero.dev"
SECTIONS = [  # (folder, workshop slug), in course order; the NN- prefix keeps folders sorted that way
    ("01-before-we-start", "before-we-start-6f02cf09"),
    ("02-domain-language", "domain-language-d7e88814"),
    ("03-wayfinder", "wayfinder-a3c38c6f"),
    ("04-review", "review-5abc7b13"),
    ("05-codebase-design", "codebase-design-7c870ee3"),
    ("06-feedback-loops", "feedback-loops-064bd1c1"),
    ("07-software-factory-part-one", "software-factory-part-one-c2a4063e"),
    ("08-software-factory-part-two", "software-factory-part-two-ca361295"),
    ("09-office-hours", "office-hours-40ff4d2c"),
]
COURSE_TITLE = "Software Factories for Real Engineers"


def opener(cookie_file):
    jar = http.cookiejar.MozillaCookieJar(cookie_file)
    jar.load(ignore_discard=True, ignore_expires=True)
    op = urllib.request.build_opener(urllib.request.HTTPCookieProcessor(jar))
    op.addheaders = [("User-Agent", "Mozilla/5.0")]
    return op


def get(op, url):
    """Return the page HTML, or None if it redirects away (signed out / no such page)."""
    time.sleep(1)  # be gentle
    try:
        r = op.open(url)
    except urllib.error.HTTPError as e:
        if e.code == 404:
            return None
        raise
    if "denied=" in r.geturl():
        sys.exit(f"Signed out at {url}; refresh the cookie file.")
    return r.read().decode("utf-8", "replace") if r.geturl().rstrip("/") == url.rstrip("/") else None


def rsc_payload(html):
    parts = []
    for m in re.finditer(r'self\.__next_f\.push\((\[.*?\])\)</script>', html, re.S):
        try:
            arr = json.loads(m.group(1))
        except json.JSONDecodeError:
            continue
        if len(arr) > 1 and isinstance(arr[1], str):
            parts.append(arr[1])
    return "".join(parts)


def text_chunks(p):
    out, b = [], p.encode("utf-8")
    for m in re.finditer(rb'(?:^|\n)([0-9a-f]+):T([0-9a-f]+),', b):
        start, n = m.end(), int(m.group(2), 16)
        out.append(b[start:start + n].decode("utf-8", "replace"))
    return out


def lessons_of(op, ws):
    p = rsc_payload(get(op, f"{SITE}/workshops/{ws}"))
    pairs = []
    for m in re.finditer(r'"title":"([^"]+)"[^{}]{0,400}?"slug":"([a-z0-9-]+)"|"slug":"([a-z0-9-]+)"[^{}]{0,400}?"title":"([^"]+)"', p):
        t = (json.loads(f'"{m.group(1) or m.group(4)}"'), m.group(2) or m.group(3))
        if t not in pairs:
            pairs.append(t)
    slugs = [s for _, s in pairs]
    i = slugs.index(ws)
    out = []
    for title, slug in pairs[i + 1:]:
        if title == COURSE_TITLE:
            break
        out.append((title, slug))
    return out


def page(op, url, want_solution):
    html = get(op, url)
    if html is None:
        return None
    p = rsc_payload(html)
    docs = [c for c in text_chunks(p) if c.startswith("# ")]
    docs = [d for d in docs if ("Solution" in d.split("\n", 1)[0]) == want_solution]
    if not docs:
        return None
    md = max(docs, key=len)
    ids = re.findall(r'"muxPlaybackId":"([A-Za-z0-9]+)"', p)
    return {"markdown": md, "playback": ids[0] if ids else None}


def has_md(folder, nn, solution):
    for f in glob.glob(os.path.join(folder, f"{nn} - *.md")):
        if ("Solution" in f) == solution:
            return f
    return None


def safe(title):
    return re.sub(r'[\\/:*?"<>|]', "", title).strip()


def vtt_to_text(vtt):
    lines, last = [], None
    for line in vtt.splitlines():
        line = re.sub(r"<[^>]+>", "", line).strip()
        if not line or line == "WEBVTT" or "-->" in line or re.fullmatch(r"\d+", line) or line.startswith(("NOTE", "Kind:", "Language:", "X-TIMESTAMP")):
            continue
        if line != last:
            lines.append(line)
        last = line
    text = " ".join(lines)
    return re.sub(r"(?<=[.?!])\s+", "\n", text) + "\n"


def fetch_video(playback, base, height):
    """Download video + English captions. Returns the captions text or None."""
    os.makedirs(os.path.dirname(base), exist_ok=True)
    if not os.path.exists(base + ".mp4"):
        subprocess.run([
            "yt-dlp", "-q", "--no-warnings", "--no-progress",
            "-f", f"bv*[height<={height}]+ba/b[height<={height}]/b",
            "--merge-output-format", "mp4",
            "--write-subs", "--sub-langs", "en", "--sub-format", "vtt",
            "-o", base + ".%(ext)s",
            f"https://stream.mux.com/{playback}.m3u8",
        ], check=False)
    vtts = glob.glob(glob.escape(base) + "*.vtt")
    return vtt_to_text(open(vtts[0]).read()) if vtts else None


def rebuild_transcripts():
    """Regenerate raw/transcripts/ from the .vtt captions saved beside each video."""
    for vtt in sorted(glob.glob(os.path.join(ROOT, "videos/*/*.en.vtt"))):
        section = os.path.basename(os.path.dirname(vtt))
        stem = os.path.basename(vtt)[:-len(".en.vtt")]
        tdir = os.path.join(ROOT, "raw/transcripts", section)
        os.makedirs(tdir, exist_ok=True)
        open(os.path.join(tdir, stem + ".txt"), "w").write(vtt_to_text(open(vtt).read()))
    print("transcripts rebuilt")


def main():
    if "--rebuild-transcripts" in sys.argv:
        return rebuild_transcripts()
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    op = opener(sys.argv[1])
    pages_only = "--pages-only" in sys.argv
    height = int(sys.argv[sys.argv.index("--height") + 1]) if "--height" in sys.argv else 720
    manifest = []
    for section, ws in SECTIONS:
        lessons = lessons_of(op, ws)
        print(f"== {section}: {len(lessons)} lessons", flush=True)
        folder = os.path.join(ROOT, "raw/lessons", section)
        os.makedirs(folder, exist_ok=True)
        for n, (title, slug) in enumerate(lessons, 1):
            nn = f"{n:02d}"
            url = f"{SITE}/workshops/{ws}/{slug}"
            entry = {"section": section, "nn": nn, "title": title, "slug": slug, "url": url}
            for kind, want_sol, suffix in (("lecture", False, ""), ("solution", True, "-solution")):
                existing = has_md(folder, nn, want_sol)
                got = page(op, url + ("/solution" if want_sol else ""), want_sol)
                if got is None:
                    if existing:
                        entry[kind] = {"markdown": os.path.relpath(existing, ROOT), "playback": None}
                    continue
                if existing:
                    path = existing
                else:
                    has_sol = want_sol or page(op, url + "/solution", True) is not None
                    label = " - Solution" if want_sol else (" - Lecture" if has_sol else "")
                    path = os.path.join(folder, f"{nn} - {safe(title)}{label}.md")
                    open(path, "w").write(got["markdown"])
                    print("  wrote", os.path.relpath(path, ROOT), flush=True)
                entry[kind] = {"markdown": os.path.relpath(path, ROOT), "playback": got["playback"]}
                if got["playback"] and not pages_only:
                    stem = re.sub(r"-[0-9a-f]{8}$", "", slug)
                    base = os.path.join(ROOT, "videos", section, f"{nn}-{stem}{suffix}")
                    text = fetch_video(got["playback"], base, height)
                    if text:
                        tdir = os.path.join(ROOT, "raw/transcripts", section)
                        os.makedirs(tdir, exist_ok=True)
                        open(os.path.join(tdir, os.path.basename(base) + ".txt"), "w").write(text)
                    entry[kind]["video"] = os.path.relpath(base + ".mp4", ROOT) if os.path.exists(base + ".mp4") else None
                    print(f"  video {os.path.basename(base)}: {'ok' if entry[kind]['video'] else 'MISSING'}", flush=True)
            manifest.append(entry)
            json.dump(manifest, open(os.path.join(ROOT, "raw/course-manifest.json"), "w"), indent=1)
    print("done", len(manifest), "lessons")


if __name__ == "__main__":
    main()
