"""Build site.html (the whole wiki as one offline-readable page) and COURSE.md.

    python3 build-site.py                 # build
    python3 build-site.py --fetch-images  # first download lecture images into assets/

Pages follow the course: one nav group per section, in the website's order
(raw/course-manifest.json), each lecture followed by its solution and my notes
(wiki/<NN-section>/NN-*.md). Each lecture/solution page gets its video
(videos/<NN-section>/NN-slug[-solution].mp4) and a folded transcript
(raw/transcripts/<NN-section>/<same name>.txt). Concepts, Cadence, Practice and
the course skills come after the course, as reference.

COURSE.md is the same order as one markdown table per section, for Obsidian or
any file browser. It is generated: edit this script, not COURSE.md.

site.html loads images from assets/ and videos from videos/, so keep those two
folders next to it when copying the wiki anywhere (phone, USB stick).
"""
import glob, html, json, os, re, sys, urllib.parse, urllib.request

BASE = os.path.dirname(os.path.abspath(__file__))

SECTIONS = [  # folder under raw/lessons, raw/transcripts, videos and wiki; display name. Course order.
    ("01-before-we-start", "Before We Start"),
    ("02-domain-language", "Domain Language"),
    ("03-wayfinder", "Wayfinder"),
    ("04-review", "Review"),
    ("05-codebase-design", "Codebase Design"),
    ("06-feedback-loops", "Feedback Loops"),
    ("07-software-factory-part-one", "Software Factory Part One"),
    ("08-software-factory-part-two", "Software Factory Part Two"),
    ("09-office-hours", "Office Hours"),
]

REFERENCE = [  # (path, nav title, nav group): wiki pages outside the course flow
    ("wiki/concepts/ubiquitous-language.md", "Ubiquitous language", "Concepts"),
    ("wiki/concepts/language-drift.md", "Language drift", "Concepts"),
    ("wiki/concepts/glossary.md", "GLOSSARY.md", "Concepts"),
    ("wiki/concepts/glossary-pruning.md", "Glossary pruning", "Concepts"),
    ("wiki/concepts/adr.md", "ADR", "Concepts"),
    ("wiki/concepts/primary-vs-secondary-sources.md", "Primary vs secondary", "Concepts"),
    ("wiki/concepts/grilling.md", "Grilling", "Concepts"),
    ("wiki/concepts/grill-with-docs.md", "/grill-with-docs", "Concepts"),
    ("wiki/concepts/scenario-testing.md", "Scenario testing", "Concepts"),
    ("wiki/cadence/cadence.md", "Cadence", "Cadence (demo app)"),
    ("wiki/cadence/glossary-evolution.md", "Glossary evolution", "Cadence (demo app)"),
    ("wiki/cadence/adr-log.md", "ADR log", "Cadence (demo app)"),
    ("wiki/practice/cheatsheet.md", "Cheat sheet", "Practice"),
    ("wiki/practice/quiz.md", "Quiz", "Practice"),
    ("wiki/practice/cruise-exercises.md", "Cruise exercises", "Practice"),
]

MANIFEST = json.load(open(os.path.join(BASE, "raw/course-manifest.json")))


def page(rel, title, group, num="", eyebrow=None, label=None, sub=False):
    """One reader page. eyebrow: line above the H1; label: name on prev/next; sub: indented in nav."""
    return {"rel": rel, "title": title, "group": group, "num": num,
            "eyebrow": eyebrow or group, "label": label or title, "sub": sub}


def section_overview(d):
    p = os.path.join("wiki", d, "README.md")
    return p if os.path.exists(os.path.join(BASE, p)) else None


def lesson_notes(d, nn):
    hits = sorted(glob.glob(os.path.join(BASE, "wiki", d, nn + "-*.md")))
    return os.path.relpath(hits[0], BASE) if hits else None


def course():
    """[(section number, folder, name, [manifest lessons])] in course order."""
    return [(i, d, name, [l for l in MANIFEST if l["section"] == d])
            for i, (d, name) in enumerate(SECTIONS, 1)]


PAGES = [page("README.md", "Start here", "Orientation"),
         page("COURSE.md", "Course outline", "Orientation"),
         page("index.md", "Index", "Orientation")]
for i, d, name, lessons in course():
    group, where = f"{i} · {name}", f"Section {i} of {len(SECTIONS)} · {name}"
    if section_overview(d):
        PAGES.append(page(section_overview(d), "Section notes", group,
                          eyebrow=f"{where} · my notes", label=f"{i} · {name}: section notes"))
    for l in lessons:
        at, code = f"{where} · Lesson {int(l['nn'])} of {len(lessons)}", f"{i}.{l['nn']}"
        PAGES.append(page(l["lecture"]["markdown"], l["title"], group, num=l["nn"],
                          eyebrow=at, label=f"{code} {l['title']}"))
        if l.get("solution"):
            PAGES.append(page(l["solution"]["markdown"], "Solution", group, sub=True,
                              eyebrow=at + " · solution", label=f"{code} {l['title']}: solution"))
        if lesson_notes(d, l["nn"]):
            PAGES.append(page(lesson_notes(d, l["nn"]), "My notes", group, sub=True,
                              eyebrow=at + " · my notes", label=f"{code} {l['title']}: my notes"))
PAGES += [page(*r) for r in REFERENCE]
PAGES += [page(os.path.relpath(f, BASE), os.path.basename(f)[:-3], "Source: skills")
          for f in sorted(glob.glob(os.path.join(BASE, "raw/skills/*.md")))]
PAGES += [page("schema/AGENTS.md", "Wiki schema", "Meta"), page("log.md", "Log", "Meta")]

IMG_RE = re.compile(r"https://res\.cloudinary\.com/[^\s)\"']+\.(?:png|jpe?g|gif|webp)")
MEDIA_RE = re.compile(r"\.(mp4|vtt|txt|png|jpe?g|gif|webp)$", re.I)


def write_course_outline():
    q = lambda p: urllib.parse.quote(p)
    out = ["# Course outline", "",
           "Every lesson in the website's order. Generated by `build-site.py` from "
           "`raw/course-manifest.json`, so don't edit it by hand.", "",
           "In `site.html` the nav, **Next** and the ←/→ keys walk this same order. "
           "In Obsidian, the numbered folders sort the same way.", ""]
    for i, d, name, lessons in course():
        out += [f"## {i} · {name}", ""]
        if section_overview(d):
            out += [f"Section notes: [overview]({q(section_overview(d))})", ""]
        out += ["| # | Lesson | Solution | Videos | My notes |", "|---|---|---|---|---|"]
        for l in lessons:
            lec, sol = l["lecture"], l.get("solution") or {}
            vids = [f"[▶ lecture]({q(lec['video'])})"] if lec.get("video") else []
            vids += [f"[▶ solution]({q(sol['video'])})"] if sol.get("video") else []
            solution = "[solution](%s)" % q(sol["markdown"]) if sol.get("markdown") else ""
            notes = lesson_notes(d, l["nn"])
            notes = "[notes](%s)" % q(notes) if notes else ""
            out.append(f"| {i}.{l['nn']} | [{l['title']}]({q(lec['markdown'])}) "
                       f"| {solution} | {' · '.join(vids)} | {notes} |")
        out.append("")
    open(os.path.join(BASE, "COURSE.md"), "w").write("\n".join(out))


def page_id(rel):
    rel = re.sub(r"\.(md|txt)$", "", rel)
    return re.sub(r"[^a-z0-9/]+", "-", rel.lower()).strip("-")


def asset_path(url):
    return os.path.join(BASE, "assets", url.rsplit("/", 1)[-1])


def fetch_images():
    urls = set()
    for p in PAGES:
        urls |= set(IMG_RE.findall(open(os.path.join(BASE, p["rel"])).read()))
    for url in sorted(urls):
        dest = asset_path(url)
        if not os.path.exists(dest):
            urllib.request.urlretrieve(url, dest)
            print("fetched", os.path.basename(dest))


def clean_course_jsx(md):
    """Turn the course's MDX components into plain markdown."""
    def commitmap(m):
        items = re.findall(r'<Commit id="([^"]+)">(.*?)</Commit>', m.group(0), re.S)
        return "**Checkpoints:**\n\n" + "\n".join(f"- `{i}`: {t.strip()}" for i, t in items) + "\n"
    md = re.sub(r"<CommitMap.*?</CommitMap>", commitmap, md, flags=re.S)

    def prereqs(m):
        items = re.findall(r'<Prerequisite href="([^"]+)">(.*?)</Prerequisite>', m.group(0), re.S)
        return "**Prerequisites (crash course):**\n\n" + "\n".join(f"- {t.strip()} ([link]({h}))" for h, t in items) + "\n"
    md = re.sub(r"<Prerequisites.*?</Prerequisites>", prereqs, md, flags=re.S)

    def quizq(m):
        body = m.group(1)
        q = re.search(r'question: "((?:[^"\\]|\\.)*)",\n', body)
        choices = re.findall(r'\{ answer: "(\w)", label: "((?:[^"\\]|\\.)*)" \}', body)
        correct = re.search(r'correct: "(\w)"', body)
        ans = re.search(r'answer: "((?:[^"\\]|\\.)*)"\s*\n\s*\}\} />', m.group(0))
        unq = lambda s: s.replace('\\"', '"')
        out = f"**Quiz:** {unq(q.group(1)) if q else ''}\n\n"
        out += "\n".join(f"- {a}) {unq(l)}" for a, l in choices) + "\n\n"
        out += f"<details><summary>Answer</summary>\n\n**{correct.group(1) if correct else '?'}**. {unq(ans.group(1)) if ans else ''}\n</details>\n"
        return out
    md = re.sub(r"<QuizQuestion data=\{\{(.*?)\}\} />", quizq, md, flags=re.S)
    return re.sub(r"</?Quiz>", "", md)


def rewrite_links(md, rel, known):
    """Links to pages become page ids; links to videos/transcripts become paths relative to site.html."""
    here = os.path.dirname(rel)

    def link(m):
        text, target = m.group(1), m.group(2)
        if re.match(r"^(https?:|mailto:|#|data:)", target):
            return m.group(0)
        path = os.path.normpath(os.path.join(here, urllib.parse.unquote(target.split("#")[0])))
        pid = page_id(path)
        if pid in known:
            return f"[{text}](./{pid})"
        if MEDIA_RE.search(path) and os.path.exists(os.path.join(BASE, path)):
            return f"[{text}]({urllib.parse.quote(path)})"
        return m.group(0)
    return re.sub(r"(?<!!)\[([^\]]*)\]\(([^)\s]+)\)", link, md)


def local_images(md):
    def img(m):
        p = asset_path(m.group(0))
        return "assets/" + os.path.basename(p) if os.path.exists(p) else m.group(0)
    return IMG_RE.sub(img, md)


def media_for(rel):
    """(video path, transcript path) pairs for a lecture/solution page or a lesson's notes page."""
    m = re.match(r"raw/lessons/([^/]+)/(\d\d) - .*?( - Solution)?\.md$", rel)
    if m:
        section, nn, kinds = m.group(1), m.group(2), [bool(m.group(3))]
    else:
        m = re.match(r"wiki/(\d\d-[^/]+)/(\d\d)-", rel)
        if not m:
            return []
        section, nn, kinds = m.group(1), m.group(2), [False, True]
    out = []
    for solution in kinds:
        for v in sorted(glob.glob(os.path.join(BASE, "videos", section, nn + "-*.mp4"))):
            if v.endswith("-solution.mp4") == solution:
                stem = os.path.basename(v)[:-4]
                out.append((solution, os.path.relpath(v, BASE),
                            os.path.join(BASE, "raw/transcripts", section, stem + ".txt")))
    return out


def media_block(rel):
    items = media_for(rel)
    both = len(items) > 1
    vids, trans = "", ""
    for solution, video, transcript in items:
        label = ("Solution video" if solution else "Lecture video") if both else ""
        if label:
            vids += f"**{label}**\n\n"
        src = urllib.parse.quote(video) + "#t=0.5"
        vtt = video[:-4] + ".en.vtt"
        track = (f'<track kind="captions" srclang="en" label="English" src="{urllib.parse.quote(vtt)}">'
                 if os.path.exists(os.path.join(BASE, vtt)) else "")
        vids += (f'<video controls preload="metadata" style="width:100%;border-radius:6px" '
                 f'src="{src}">{track}</video>\n\n')
        if os.path.exists(transcript) and rel.startswith("raw/"):
            paras = [p.strip() for p in open(transcript).read().split("\n") if p.strip()]
            body = "".join(f"<p>{html.escape(p)}</p>" for p in paras)
            trans += f"\n\n<details><summary>Transcript</summary>{body}</details>\n"
    return vids, trans


def main():
    write_course_outline()
    if "--fetch-images" in sys.argv:
        os.makedirs(os.path.join(BASE, "assets"), exist_ok=True)
        fetch_images()
    known = {page_id(p["rel"]) for p in PAGES}
    pages = []
    for p in PAGES:
        rel = p["rel"]
        md = open(os.path.join(BASE, rel)).read()
        if rel.startswith("raw/lessons/"):
            md = clean_course_jsx(md)
        md = local_images(rewrite_links(md, rel, known))
        vids, trans = media_block(rel)
        if vids:  # right after the page's H1
            head, sep, rest = md.partition("\n")
            md = head + sep + "\n" + vids + rest
        md += trans
        pages.append({"id": page_id(rel), "file": rel, "md": md,
                      **{k: p[k] for k in ("title", "group", "num", "eyebrow", "label", "sub")}})

    data = json.dumps(pages, ensure_ascii=False).replace("</", "<\\/")
    vendor = lambda f: open(os.path.join(BASE, "vendor", f)).read().replace("</script", "<\\/script")
    out = open(os.path.join(BASE, ".template.html")).read()
    out = out.replace("__MARKED__", vendor("marked.min.js")).replace("__HLJS__", vendor("highlight.min.js"))
    out = out.replace("__DATA__", data)
    open(os.path.join(BASE, "site.html"), "w").write(out)
    nvid = sum(len(media_for(p["rel"])) for p in PAGES if p["rel"].startswith("raw/"))
    print(f"wrote COURSE.md and site.html: {len(pages)} pages, {nvid} videos linked, {len(out) // 1024} KB")


if __name__ == "__main__":
    main()
