"""Build site.html: one self-contained, offline-readable file of the whole wiki.

    python3 build-site.py                 # build
    python3 build-site.py --fetch-images  # first download lecture images into assets/

Pages are listed in PAGES below; raw lessons, skills and transcripts are added
automatically. Relative .md links are rewritten to in-page routes, and images in
assets/ are embedded as data URIs so site.html works on its own (e.g. on a phone).
"""
import base64, glob, json, mimetypes, os, re, sys, urllib.parse, urllib.request

BASE = os.path.dirname(os.path.abspath(__file__))

# (path, nav title, nav group, number shown in nav)
PAGES = [
    ("README.md", "Start here", "Orientation", ""),
    ("index.md", "Index", "Orientation", ""),
    ("wiki/lessons/01-domain-language.md", "Domain Language", "Lessons: Domain Language", "01"),
    ("wiki/lessons/02-using-grill-with-docs.md", "Using /grill-with-docs ★", "Lessons: Domain Language", "02"),
    ("wiki/lessons/03-adrs.md", "ADRs", "Lessons: Domain Language", "03"),
    ("wiki/lessons/04-writing-an-adr.md", "Writing an ADR", "Lessons: Domain Language", "04"),
    ("wiki/lessons/05-pruning-the-glossary.md", "Pruning the Glossary", "Lessons: Domain Language", "05"),
    ("wiki/lessons/06-pruning-the-adrs.md", "Pruning the ADR pile", "Lessons: Domain Language", "06"),
    ("wiki/concepts/ubiquitous-language.md", "Ubiquitous language", "Concepts", ""),
    ("wiki/concepts/language-drift.md", "Language drift", "Concepts", ""),
    ("wiki/concepts/glossary.md", "GLOSSARY.md", "Concepts", ""),
    ("wiki/concepts/glossary-pruning.md", "Glossary pruning", "Concepts", ""),
    ("wiki/concepts/adr.md", "ADR", "Concepts", ""),
    ("wiki/concepts/primary-vs-secondary-sources.md", "Primary vs secondary", "Concepts", ""),
    ("wiki/concepts/grilling.md", "Grilling", "Concepts", ""),
    ("wiki/concepts/grill-with-docs.md", "/grill-with-docs", "Concepts", ""),
    ("wiki/concepts/scenario-testing.md", "Scenario testing", "Concepts", ""),
    ("wiki/cadence/cadence.md", "Cadence", "Cadence (demo app)", ""),
    ("wiki/cadence/glossary-evolution.md", "Glossary evolution", "Cadence (demo app)", ""),
    ("wiki/cadence/adr-log.md", "ADR log", "Cadence (demo app)", ""),
    ("wiki/practice/cheatsheet.md", "Cheat sheet", "Practice", ""),
    ("wiki/practice/quiz.md", "Quiz", "Practice", ""),
    ("wiki/practice/cruise-exercises.md", "Cruise exercises", "Practice", ""),
    ("schema/AGENTS.md", "Wiki schema", "Meta", ""),
    ("log.md", "Log", "Meta", ""),
]
for f in sorted(glob.glob(os.path.join(BASE, "raw/lessons/*/*.md"))):
    rel = os.path.relpath(f, BASE)
    PAGES.append((rel, os.path.basename(f)[:-3], "Source: lectures", ""))
for f in sorted(glob.glob(os.path.join(BASE, "raw/transcripts/*.txt"))):
    rel = os.path.relpath(f, BASE)
    PAGES.append((rel, os.path.basename(f).rsplit(".", 1)[0] + " (transcript)", "Source: lectures", ""))
for f in sorted(glob.glob(os.path.join(BASE, "raw/skills/*.md"))):
    rel = os.path.relpath(f, BASE)
    PAGES.append((rel, os.path.basename(f)[:-3], "Source: skills", ""))

IMG_RE = re.compile(r"https://res\.cloudinary\.com/[^\s)\"']+\.(?:png|jpe?g|gif|webp)")


def page_id(rel):
    rel = re.sub(r"\.(md|txt)$", "", rel)
    return re.sub(r"[^a-z0-9/]+", "-", rel.lower()).strip("-")


def asset_path(url):
    return os.path.join(BASE, "assets", url.rsplit("/", 1)[-1])


def fetch_images():
    urls = set()
    for rel, *_ in PAGES:
        urls |= set(IMG_RE.findall(open(os.path.join(BASE, rel)).read()))
    for url in sorted(urls):
        dest = asset_path(url)
        if not os.path.exists(dest):
            urllib.request.urlretrieve(url, dest)
            print("fetched", os.path.basename(dest))


def clean_course_jsx(md):
    """Turn the course's <CommitMap>/<Quiz> components into plain markdown."""
    def commitmap(m):
        items = re.findall(r'<Commit id="([^"]+)">(.*?)</Commit>', m.group(0), re.S)
        return "**Checkpoints:**\n\n" + "\n".join(f"- `{i}`: {t.strip()}" for i, t in items) + "\n"
    md = re.sub(r"<CommitMap.*?</CommitMap>", commitmap, md, flags=re.S)

    def quizq(m):
        body = m.group(1)
        q = re.search(r'question: "(.*?)",\n', body)
        choices = re.findall(r'\{ answer: "(\w)", label: "(.*?)" \}', body)
        correct = re.search(r'correct: "(\w)"', body)
        ans = re.search(r'answer: "((?:[^"\\]|\\.)*)"\s*\n\s*\}\} />', m.group(0))
        out = f"**Quiz:** {q.group(1) if q else ''}\n\n"
        out += "\n".join(f"- {a}) {l}" for a, l in choices) + "\n\n"
        out += f"<details><summary>Answer</summary>\n\n**{correct.group(1) if correct else '?'}**. {ans.group(1) if ans else ''}\n</details>\n"
        return out
    md = re.sub(r"<QuizQuestion data=\{\{(.*?)\}\} />", quizq, md, flags=re.S)
    return re.sub(r"</?Quiz>", "", md)


def rewrite_links(md, rel, known):
    here = os.path.dirname(rel)

    def link(m):
        text, target = m.group(1), m.group(2)
        if re.match(r"^(https?:|mailto:|#)", target):
            return m.group(0)
        path = os.path.normpath(os.path.join(here, urllib.parse.unquote(target.split("#")[0])))
        pid = page_id(path)
        return f"[{text}](./{pid})" if pid in known else m.group(0)
    return re.sub(r"(?<!!)\[([^\]]*)\]\(([^)\s]+)\)", link, md)


def embed_images(md):
    def img(m):
        p = asset_path(m.group(0))
        if not os.path.exists(p):
            return m.group(0)
        mime = mimetypes.guess_type(p)[0] or "image/png"
        return f"data:{mime};base64," + base64.b64encode(open(p, "rb").read()).decode()
    return IMG_RE.sub(img, md)


def video_block(rel):
    """A player for videos/NN-*.mp4, attached to lesson NN's wiki and raw pages.

    Videos stay next to site.html (too big to embed), so site.html needs the
    videos/ folder beside it to play them.
    """
    m = re.match(r"(?:wiki/lessons/|raw/lessons/[^/]+/)(\d\d)", rel)
    if not m:
        return ""
    vids = sorted(glob.glob(os.path.join(BASE, "videos", m.group(1) + "-*.mp4")))
    return "".join(
        f'<video controls preload="metadata" style="width:100%;border-radius:6px" '
        f'src="videos/{os.path.basename(v)}#t=0.5"></video>\n\n' for v in vids)


def main():
    if "--fetch-images" in sys.argv:
        os.makedirs(os.path.join(BASE, "assets"), exist_ok=True)
        fetch_images()
    known = {page_id(rel) for rel, *_ in PAGES}
    pages = []
    for rel, title, group, num in PAGES:
        md = open(os.path.join(BASE, rel)).read()
        if rel.endswith(".txt"):
            md = f"# {title}\n\n" + "\n\n".join(p.strip() for p in md.split("\n") if p.strip())
        if rel.startswith("raw/lessons/"):
            md = clean_course_jsx(md)
        md = embed_images(rewrite_links(md, rel, known))
        video = video_block(rel)
        if video:  # after the page's H1
            head, sep, rest = md.partition("\n")
            md = head + sep + "\n" + video + rest
        pages.append({"id": page_id(rel), "file": rel, "title": title, "group": group, "num": num, "md": md})

    data = json.dumps(pages, ensure_ascii=False).replace("</", "<\\/")
    vendor = lambda f: open(os.path.join(BASE, "vendor", f)).read().replace("</script", "<\\/script")
    html = open(os.path.join(BASE, ".template.html")).read()
    html = html.replace("__MARKED__", vendor("marked.min.js")).replace("__HLJS__", vendor("highlight.min.js"))
    html = html.replace("__DATA__", data)
    open(os.path.join(BASE, "site.html"), "w").write(html)
    print(f"wrote site.html: {len(pages)} pages, {len(html) // 1024} KB")


if __name__ == "__main__":
    main()
