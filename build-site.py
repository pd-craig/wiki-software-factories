"""Build site.html (the whole wiki as one offline website) and COURSE.md.

    python3 build-site.py                 # build
    python3 build-site.py --fetch-images  # first download lecture images into assets/

site.html reads like the course website. The sidebar lists the nine sections in
course order (raw/course-manifest.json). Open a section and it lists its lessons.
Each lesson is one page with up to three tabs:

    Lecture    raw/lessons/<NN-section>/NN - Title[ - Lecture].md, with its video and transcript
    Solution   raw/lessons/<NN-section>/NN - Title - Solution.md, with its video and transcript
    My notes   wiki/<NN-section>/NN-*.md

Each section also has an overview page: its lessons, then wiki/<NN-section>/README.md.
Concepts, Cadence, Practice, the course skills and the wiki's own pages sit under
Reference, after the course. Next/Previous and the arrow keys walk everything in
that order: section overview, then each lesson's lecture, solution and notes.

COURSE.md is the same order as one markdown table per section, for Obsidian or
any file browser. It is generated: edit this script, not COURSE.md.

site.html loads images from assets/ and videos from videos/, so keep those two
folders next to it when copying the wiki anywhere (phone, USB stick).
"""
import glob, json, os, re, sys, urllib.parse, urllib.request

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

REFERENCE = [  # (sidebar group, [(path, title)]): wiki pages outside the course flow
    ("Concepts", [
        ("wiki/concepts/ubiquitous-language.md", "Ubiquitous language"),
        ("wiki/concepts/language-drift.md", "Language drift"),
        ("wiki/concepts/glossary.md", "GLOSSARY.md"),
        ("wiki/concepts/glossary-pruning.md", "Glossary pruning"),
        ("wiki/concepts/adr.md", "ADR"),
        ("wiki/concepts/primary-vs-secondary-sources.md", "Primary vs secondary"),
        ("wiki/concepts/grilling.md", "Grilling"),
        ("wiki/concepts/grill-with-docs.md", "/grill-with-docs"),
        ("wiki/concepts/scenario-testing.md", "Scenario testing"),
    ]),
    ("Cadence (demo app)", [
        ("wiki/cadence/cadence.md", "Cadence"),
        ("wiki/cadence/glossary-evolution.md", "Glossary evolution"),
        ("wiki/cadence/adr-log.md", "ADR log"),
    ]),
    ("Practice", [
        ("wiki/practice/cheatsheet.md", "Cheat sheet"),
        ("wiki/practice/quiz.md", "Quiz"),
        ("wiki/practice/cruise-exercises.md", "Cruise exercises"),
    ]),
    ("Course skills", None),  # every raw/skills/*.md, filled in by reference()
    ("About this wiki", [
        ("COURSE.md", "Course outline"),
        ("index.md", "Index"),
        ("schema/AGENTS.md", "Wiki schema"),
        ("log.md", "Log"),
    ]),
]

TABS = [("lecture", "Lecture"), ("solution", "Solution"), ("notes", "My notes")]

MANIFEST = json.load(open(os.path.join(BASE, "raw/course-manifest.json")))

IMG_RE = re.compile(r"https://res\.cloudinary\.com/[^\s)\"']+\.(?:png|jpe?g|gif|webp)")
MEDIA_RE = re.compile(r"\.(mp4|vtt|txt|png|jpe?g|gif|webp)$", re.I)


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


def reference():
    """[(group, [(path, title)])] with the course skills listed."""
    skills = [(os.path.relpath(f, BASE), os.path.basename(f)[:-3])
              for f in sorted(glob.glob(os.path.join(BASE, "raw/skills/*.md")))]
    return [(g, pages if pages is not None else skills) for g, pages in REFERENCE]


def ref_id(rel):
    """wiki/concepts/adr.md -> concepts/adr; raw/skills/grilling-SKILL.md -> skills/grilling-skill."""
    rel = re.sub(r"^(wiki|raw)/", "", re.sub(r"\.md$", "", rel))
    return re.sub(r"[^a-z0-9/]+", "-", rel.lower()).strip("-")


def page_id(rel):
    """The id the old one-list site used for a page; kept so its #links still open."""
    rel = re.sub(r"\.(md|txt)$", "", rel)
    return re.sub(r"[^a-z0-9/]+", "-", rel.lower()).strip("-")


def lesson_tabs(d, l):
    """[(key, label, markdown path, video path or None)] for one lesson, in tab order."""
    files = {"lecture": l["lecture"], "solution": l.get("solution"),
             "notes": {"markdown": lesson_notes(d, l["nn"])}}
    return [(key, label, files[key]["markdown"], files[key].get("video"))
            for key, label in TABS if files[key] and files[key].get("markdown")]


def routes():
    """Every file that is a page in site.html -> its route (the part after #)."""
    out = {"README.md": "/"}
    for _, d, _, lessons in course():
        out[f"raw/lessons/{d}"] = out[f"wiki/{d}"] = f"/{d}"  # folder links open the section
        if section_overview(d):
            out[section_overview(d)] = f"/{d}"
        for l in lessons:
            for key, _, rel, _ in lesson_tabs(d, l):
                out[rel] = f"/{d}/{l['nn']}" + ("" if key == "lecture" else "/" + key)
    for _, pages in reference():
        for rel, _ in pages:
            out[rel] = "/ref/" + ref_id(rel)
    return out


def write_course_outline():
    q = lambda p: urllib.parse.quote(p)
    out = ["# Course outline", "",
           "Every lesson in the website's order. Generated by `build-site.py` from "
           "`raw/course-manifest.json`, so don't edit it by hand.", "",
           "In `site.html` the sidebar, **Next** and the ←/→ keys walk this same order. "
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


def asset_path(url):
    return os.path.join(BASE, "assets", url.rsplit("/", 1)[-1])


def fetch_images(files):
    urls = set()
    for rel in files:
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


def rewrite_links(md, rel, route_of):
    """Links to pages become #routes; links to videos/transcripts become paths relative to site.html."""
    here = os.path.dirname(rel)

    def link(m):
        text, target = m.group(1), m.group(2)
        if re.match(r"^(https?:|mailto:|#|data:)", target):
            return m.group(0)
        path = os.path.normpath(os.path.join(here, urllib.parse.unquote(target.split("#")[0])))
        if path in route_of:
            return f"[{text}](#{route_of[path]})"
        if MEDIA_RE.search(path) and os.path.exists(os.path.join(BASE, path)):
            return f"[{text}]({urllib.parse.quote(path)})"
        return m.group(0)
    return re.sub(r"(?<!!)\[([^\]]*)\]\(([^)\s]+)\)", link, md)


def local_images(md):
    def img(m):
        p = asset_path(m.group(0))
        return "assets/" + os.path.basename(p) if os.path.exists(p) else m.group(0)
    return IMG_RE.sub(img, md)


def read_md(rel, route_of, drop_h1=False):
    md = open(os.path.join(BASE, rel)).read()
    if rel.startswith("raw/lessons/"):
        md = clean_course_jsx(md)
    if drop_h1:  # the page header shows the title, so the file's own H1 would repeat it
        md = re.sub(r"\A\s*# [^\n]*\n", "", md)
    return local_images(rewrite_links(md, rel, route_of))


def media(video):
    """Video, captions and transcript paragraphs for a lecture or solution tab."""
    if not video or not os.path.exists(os.path.join(BASE, video)):
        return {}
    vtt = video[:-4] + ".en.vtt"
    section, stem = video.split("/")[1], os.path.basename(video)[:-4]
    transcript = os.path.join(BASE, "raw/transcripts", section, stem + ".txt")
    return {
        "video": urllib.parse.quote(video),
        "vtt": urllib.parse.quote(vtt) if os.path.exists(os.path.join(BASE, vtt)) else None,
        "transcript": [p.strip() for p in open(transcript).read().split("\n") if p.strip()]
        if os.path.exists(transcript) else [],
    }


def build_site():
    route_of = routes()
    sections = []
    for i, d, name, lessons in course():
        overview = section_overview(d)
        sections.append({
            "n": i, "id": d, "name": name,
            "overview": read_md(overview, route_of, drop_h1=True) if overview else None,
            "lessons": [{
                "nn": l["nn"], "title": l["title"], "url": l.get("url"),
                "exercise": bool(l.get("solution")),
                "tabs": [{"key": key, "label": label, "file": rel,
                          "md": read_md(rel, route_of, drop_h1=True), **media(video)}
                         for key, label, rel, video in lesson_tabs(d, l)],
            } for l in lessons],
        })
    ref = [{"group": g, "pages": [{"id": ref_id(rel), "title": title, "file": rel,
                                   "md": read_md(rel, route_of)} for rel, title in pages]}
           for g, pages in reference()]
    aliases = {page_id(rel): r for rel, r in route_of.items()}
    return {"home": read_md("README.md", route_of, drop_h1=True),
            "sections": sections, "reference": ref, "aliases": aliases}, route_of


def main():
    write_course_outline()
    site, route_of = build_site()
    if "--fetch-images" in sys.argv:
        os.makedirs(os.path.join(BASE, "assets"), exist_ok=True)
        fetch_images([rel for rel in route_of if rel.endswith(".md")])
        site, route_of = build_site()  # again, now with the local image paths

    data = json.dumps(site, ensure_ascii=False).replace("</", "<\\/")
    vendor = lambda f: open(os.path.join(BASE, "vendor", f)).read().replace("</script", "<\\/script")
    fill = {"__MARKED__": vendor("marked.min.js"), "__HLJS__": vendor("highlight.min.js"), "__DATA__": data}
    # one pass, so text we insert is never searched again (highlight.js itself contains "__DATA__")
    out = re.sub("|".join(fill), lambda m: fill[m.group(0)], open(os.path.join(BASE, ".template.html")).read())
    open(os.path.join(BASE, "site.html"), "w").write(out)

    lessons = [l for s in site["sections"] for l in s["lessons"]]
    tabs = [t for l in lessons for t in l["tabs"]]
    print(f"wrote COURSE.md and site.html: {len(site['sections'])} sections, {len(lessons)} lessons, "
          f"{sum(t['key'] == 'solution' for t in tabs)} solutions, {sum(t['key'] == 'notes' for t in tabs)} notes, "
          f"{sum(bool(t.get('video')) for t in tabs)} videos, "
          f"{sum(len(g['pages']) for g in site['reference'])} reference pages, {len(out) // 1024} KB")


if __name__ == "__main__":
    main()
