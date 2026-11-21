"""Build site.html: the whole wiki as one offline-readable page.

    python3 build-site.py                 # build
    python3 build-site.py --fetch-images  # first download lecture images into assets/

Wiki pages are listed in PAGES; every lecture in raw/lessons/<section>/ is added
automatically, grouped by course section. Each lecture/solution page gets its
video (videos/<section>/NN-slug[-solution].mp4) and a folded transcript
(raw/transcripts/<section>/<same name>.txt).

site.html loads images from assets/ and videos from videos/, so keep those two
folders next to it when copying the wiki anywhere (phone, USB stick).
"""
import glob, html, json, os, re, sys, urllib.parse, urllib.request

BASE = os.path.dirname(os.path.abspath(__file__))

SECTIONS = [  # raw/lessons/<dir>, display name: course order
    ("before-we-start", "Before We Start"),
    ("domain-language", "Domain Language"),
    ("wayfinder", "Wayfinder"),
    ("review", "Review"),
    ("codebase-design", "Codebase Design"),
    ("feedback-loops", "Feedback Loops"),
    ("software-factory-part-one", "Software Factory Part One"),
    ("software-factory-part-two", "Software Factory Part Two"),
    ("office-hours", "Office Hours"),
]

# (path, nav title, nav group, number shown in nav)
PAGES = [
    ("README.md", "Start here", "Orientation", ""),
    ("index.md", "Index", "Orientation", ""),
    ("wiki/lessons/01-domain-language.md", "Domain Language", "Wiki: Domain Language", "01"),
    ("wiki/lessons/02-using-grill-with-docs.md", "Using /grill-with-docs ★", "Wiki: Domain Language", "02"),
    ("wiki/lessons/03-adrs.md", "ADRs", "Wiki: Domain Language", "03"),
    ("wiki/lessons/04-writing-an-adr.md", "Writing an ADR", "Wiki: Domain Language", "04"),
    ("wiki/lessons/05-pruning-the-glossary.md", "Pruning the Glossary", "Wiki: Domain Language", "05"),
    ("wiki/lessons/06-pruning-adrs.md", "Pruning ADRs", "Wiki: Domain Language", "06"),
    ("wiki/lessons/07-q-and-a.md", "Q&A", "Wiki: Domain Language", "07"),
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
]


def wiki_section_pages(d, name):
    """wiki/<d>/README.md (overview) then NN-*.md, titled from each page's H1."""
    out = []
    readme = os.path.join(BASE, "wiki", d, "README.md")
    if os.path.exists(readme):
        out.append((os.path.relpath(readme, BASE), "Overview", "Wiki: " + name, ""))
    for f in sorted(glob.glob(os.path.join(BASE, "wiki", d, "[0-9][0-9]-*.md"))):
        h1 = open(f).readline().lstrip("# ").strip()
        title = re.sub(r"^.*? — ", "", h1)
        title = re.sub(r"\s*\((exercise \+ solution|design exercise|optional)\)\s*$", "", title)
        out.append((os.path.relpath(f, BASE), title, "Wiki: " + name, os.path.basename(f)[:2]))
    return out


# Wiki pages for every section, in course order; Domain Language's live above.
_dl = PAGES[2:]
PAGES[2:] = wiki_section_pages("before-we-start", "Before We Start") + _dl
for d, name in SECTIONS[2:]:
    PAGES += wiki_section_pages(d, name)
for d, name in SECTIONS:
    for f in sorted(glob.glob(os.path.join(BASE, "raw/lessons", d, "*.md"))):
        fn = os.path.basename(f)[:-3]
        nn, _, title = fn.partition(" - ")
        PAGES.append((os.path.relpath(f, BASE), title, "Course: " + name, nn))
for f in sorted(glob.glob(os.path.join(BASE, "raw/skills/*.md"))):
    PAGES.append((os.path.relpath(f, BASE), os.path.basename(f)[:-3], "Source: skills", ""))
PAGES += [("schema/AGENTS.md", "Wiki schema", "Meta", ""), ("log.md", "Log", "Meta", "")]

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
    here = os.path.dirname(rel)

    def link(m):
        text, target = m.group(1), m.group(2)
        if re.match(r"^(https?:|mailto:|#|data:)", target):
            return m.group(0)
        path = os.path.normpath(os.path.join(here, urllib.parse.unquote(target.split("#")[0])))
        pid = page_id(path)
        return f"[{text}](./{pid})" if pid in known else m.group(0)
    return re.sub(r"(?<!!)\[([^\]]*)\]\(([^)\s]+)\)", link, md)


def local_images(md):
    def img(m):
        p = asset_path(m.group(0))
        return "assets/" + os.path.basename(p) if os.path.exists(p) else m.group(0)
    return IMG_RE.sub(img, md)


def media_for(rel):
    """(video path, transcript path) pairs for a lecture/solution page or wiki lesson."""
    m = re.match(r"raw/lessons/([^/]+)/(\d\d) - .*?( - Solution)?\.md$", rel)
    if m:
        section, nn, kinds = m.group(1), m.group(2), [bool(m.group(3))]
    else:
        m = re.match(r"wiki/([^/]+)/(\d\d)-", rel)
        if not m:
            return []
        section = "domain-language" if m.group(1) == "lessons" else m.group(1)
        nn, kinds = m.group(2), [False, True]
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
    if "--fetch-images" in sys.argv:
        os.makedirs(os.path.join(BASE, "assets"), exist_ok=True)
        fetch_images()
    known = {page_id(rel) for rel, *_ in PAGES}
    pages = []
    for rel, title, group, num in PAGES:
        md = open(os.path.join(BASE, rel)).read()
        if rel.startswith("raw/lessons/"):
            md = clean_course_jsx(md)
        md = local_images(rewrite_links(md, rel, known))
        vids, trans = media_block(rel)
        if vids:  # right after the page's H1
            head, sep, rest = md.partition("\n")
            md = head + sep + "\n" + vids + rest
        md += trans
        pages.append({"id": page_id(rel), "file": rel, "title": title, "group": group, "num": num, "md": md})

    data = json.dumps(pages, ensure_ascii=False).replace("</", "<\\/")
    vendor = lambda f: open(os.path.join(BASE, "vendor", f)).read().replace("</script", "<\\/script")
    out = open(os.path.join(BASE, ".template.html")).read()
    out = out.replace("__MARKED__", vendor("marked.min.js")).replace("__HLJS__", vendor("highlight.min.js"))
    out = out.replace("__DATA__", data)
    open(os.path.join(BASE, "site.html"), "w").write(out)
    nvid = sum(len(media_for(rel)) for rel, *_ in PAGES if rel.startswith("raw/"))
    print(f"wrote site.html: {len(pages)} pages, {nvid} videos linked, {len(out) // 1024} KB")


if __name__ == "__main__":
    main()
