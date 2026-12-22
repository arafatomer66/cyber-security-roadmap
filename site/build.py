"""Build the website from the Markdown files into docs/, which GitHub Pages serves.

    pip install -r site/requirements.txt
    python3 site/build.py

Edit the .md files, run this, commit docs/. New page? Add it to NAV below.
"""
import hashlib
import html
import json
import os
import posixpath
import re
import shutil
from pathlib import Path

import markdown
from pygments.formatters import HtmlFormatter

ROOT = Path(__file__).resolve().parent.parent
SITE, OUT = ROOT / "site", ROOT / "docs"
REPO = "https://github.com/arafatomer66/cyber-security-roadmap"
URL = "https://arafatomer66.github.io/cyber-security-roadmap/"

PHASES = [
    ("Foundations", "Computers, networks and enough code to automate the boring parts.", range(0, 4)),
    ("Security core", "How risk, encryption and login really work.", range(4, 7)),
    ("Hands on security", "Attack a system, fix it, then catch the attack.", range(7, 11)),
    ("Pick one track", "Go deep in one direction. You can change later.", range(11, 19)),
    ("Career", "Turn the work into a job, then grow in it.", range(19, 21)),
]
# Weeks for each phase. Keep in step with ROADMAP.md.
ROUTES = [
    ("New to tech", [14, 8, 12, 12, 6], "ROADMAP.md", "the-full-plan-52-weeks"),
    ("Developer", [4, 6, 10, 9, 4], "ROADMAP.md", "the-developer-route"),
    ("Already in IT", [6, 6, 10, 9, 4], "ROADMAP.md", "the-it-route"),
]
TRACKS = [
    ("shield-check", "Blue team", "Watch, investigate, respond", [11, 12, 14]),
    ("sword", "Red team", "Test systems with permission, then report", [13, 14]),
    ("code", "AppSec", "Help developers ship safer code", [15]),
    ("cloud", "Cloud security", "Permissions, guardrails, automation", [16]),
    ("scales", "Risk and compliance", "Turn findings into decisions", [18]),
    ("robot", "AI security", "Break and protect AI apps and agents", [15, 17]),
]


def title_of(path):
    return (ROOT / path).read_text().split("\n", 1)[0].lstrip("# ").strip()


GUIDE = [str(p.relative_to(ROOT)) for p in sorted((ROOT / "guide").glob("*.md"))]
LABS = [str(p.relative_to(ROOT)) for p in sorted((ROOT / "labs").glob("*/README.md"))]
EXAMPLES = [str(p.relative_to(ROOT)) for p in sorted((ROOT / "examples").glob("0*.md"))]
NAV = [("Start here", ["SETUP.md", "ROADMAP.md", "SKILLS-MATRIX.md", "LEGAL-AND-ETHICS.md"])]
# Each lab sits right after the module that teaches it. A new lab needs a line here.
LAB_AFTER = {3: [1, 2], 5: [3], 6: [4], 7: [14, 5], 8: [12], 10: [13], 11: [7, 8], 14: [11], 15: [10], 16: [6], 17: [9]}


def lab(number):
    return next(p for p in LABS if p.startswith(f"labs/{number:02}-"))


def steps(modules):
    """Modules and their labs, in the order you'd take them."""
    return [p for i in modules for p in [GUIDE[i]] + [lab(n) for n in LAB_AFTER.get(i, [])]]


NAV += [(name, steps(idx)) for name, _, idx in PHASES]
NAV += [
    ("Worked examples", ["examples/README.md"] + EXAMPLES),
    ("Reference", ["labs/README.md", "PROJECTS.md", "CERTIFICATIONS.md", "INTERVIEW.md", "RESOURCES.md", "GLOSSARY.md"]),
]
NAV = [(name, [p for p in pages if (ROOT / p).exists()]) for name, pages in NAV]
PAGES = [p for _, pages in NAV for p in pages]
if sorted(p for p in PAGES if p in LABS) != LABS:
    raise SystemExit("A lab is missing from LAB_AFTER, or in it twice")
TITLES = {p: re.sub(r"^((Example|Lab) \d+: |\d+\. )", "", title_of(p)) for p in PAGES}
TITLES.update({"labs/README.md": "All labs", "examples/README.md": "All examples"})


def out_path(md):
    return md[:-9] + "index.html" if md.endswith("README.md") else md[:-3] + ".html"


def href(target, page_out):
    """Relative link from one output page to another source page."""
    path = posixpath.relpath(out_path(target), posixpath.dirname(page_out) or ".")
    return re.sub(r"(^|/)index\.html$", r"\1", path) or "./"


def label(src):
    """Module 06, Lab 3 or Example 2. Empty for other pages."""
    m = re.match(r"(?:(Example|Lab) (\d+): |(\d+)\. )", title_of(src))
    return "" if not m else f"Module {m[3]}" if m[3] else f"{m[1]} {m[2]}"


def slug(name):
    return name.lower().replace(" ", "-")


def track_of(src):
    """The tracks a module or lab belongs to, as an attribute. Empty for pages everyone needs."""
    names = [slug(n) for _, n, _, idx in TRACKS if src in steps(idx)]
    return f' data-tracks="{" ".join(names)}"' if names else ""


def hours(src):
    """(shortest, longest) in hours from the Time line, or None."""
    m = re.search(r"\*\*Time:\*\* (\d+)(?: to (\d+))? hours", (ROOT / src).read_text())
    return (int(m[1]), int(m[2] or m[1])) if m else None


def length(src):
    if src in LABS:
        return "Lab"
    h = hours(src)
    return "" if not h else f"{h[0]} h" if h[0] == h[1] else f"{h[0]}-{h[1]} h"


def icon(name):
    svg = (SITE / "assets/icons" / f"{name}.svg").read_text()
    return svg.replace("<svg ", '<svg class="i" aria-hidden="true" ', 1)


TICK = f'<i class="tickmark">{icon("check")}</i>'


def esc(text):
    return html.escape(text, quote=True)


def fix_links(body, src, page_out):
    def swap(m):
        link = html.unescape(m[1])
        if re.match(r"(https?:|mailto:|#)", link):
            extra = ' rel="noopener"' if link.startswith("http") else ""
            return f'href="{esc(link)}"{extra}'
        path, _, anchor = link.partition("#")
        target = posixpath.normpath(posixpath.join(posixpath.dirname(src), path))
        anchor = f"#{anchor}" if anchor else ""
        if target == "README.md":
            return f'href="{posixpath.relpath(".", posixpath.dirname(page_out) or ".")}/{anchor}"'
        if target in PAGES:
            return f'href="{href(target, page_out)}{anchor}"'
        if not (ROOT / target).exists():
            raise SystemExit(f"Broken link in {src}: {link}")
        return f'href="{REPO}/blob/main/{target}{anchor}"'
    return re.sub(r'href="([^"]*)"', swap, body)


def chart_id(chart):
    return hashlib.sha256(chart.encode()).hexdigest()[:10]


def diagram(chart, src):
    """The diagram drawn by site/diagrams.py, once for each theme. CSS shows the right one."""
    label = re.search(r"accTitle: (.*)", chart)
    if not label:
        raise SystemExit(f"{src}: start the diagram with an accTitle line, for screen readers")
    pictures = ""
    for theme in ("light", "dark"):
        path = SITE / "diagrams" / f"{chart_id(chart)}-{theme}.svg"
        if not path.exists():
            raise SystemExit(f"{src}: diagram changed. Run python3 site/diagrams.py first")
        pictures += f'<div class="only-{theme}">{path.read_text().strip()}</div>'
    return f'<div class="diagram" role="img" aria-label="{esc(label[1].strip())}">{pictures}</div>'


def slug(value, sep="-"):
    """Same anchors as GitHub, so links work in both places."""
    return re.sub(r"[^\w\- ]", "", value.lower()).strip().replace(" ", sep)


def render(src):
    text = (ROOT / src).read_text()
    text = re.sub(r"^# .*\n", "", text, count=1)
    mermaid = []

    def keep(m):
        mermaid.append(m[1])
        return f"\n\nMERMAID{len(mermaid) - 1}\n\n"
    text = re.sub(r"```mermaid\n(.*?)```", keep, text, flags=re.S)
    md = markdown.Markdown(
        extensions=["tables", "fenced_code", "codehilite", "toc", "sane_lists", "md_in_html"],
        extension_configs={
            "codehilite": {"guess_lang": False, "css_class": "code"},
            "toc": {"slugify": slug, "toc_depth": "2-3"},
        }, tab_length=2)
    body = md.convert(text)
    for i, chart in enumerate(mermaid):
        body = body.replace(f"<p>MERMAID{i}</p>", diagram(chart, src))
    body = body.replace("<table>", '<div class="table" tabindex="0" role="group" aria-label="Table, scrolls sideways"><table>')
    body = body.replace("</table>", "</table></div>")
    body = re.sub(r"<li>\s*(?:<p>)?\[ \] ", '<li class="box">', body)
    body = re.sub(r'(<h2 id="do-this">.*?</h2>\s*)<ol>', r'\1<ol class="todo">', body, flags=re.S)
    return body, md.toc_tokens


def no_strip(body):
    return re.sub(r"^\s*<blockquote>\s*<p>[^\n]*<strong>Time:</strong>.*?</blockquote>", "", body, count=1, flags=re.S)


def meta_strip(body):
    """Turn the first '> **Time:** ...' line of a module into lesson facts and a goal."""
    m = re.match(r"\s*<blockquote>\s*<p>(.*?)</p>\s*</blockquote>", body, re.S)
    if not m or "<strong>Time:</strong>" not in m[1]:
        return "", body
    facts = goal = ""
    for part in re.split(r"\s+·\s+", m[1].strip()):
        k = re.match(r"<strong>(.*?):</strong>\s*(.*)", part, re.S)
        text = k[2][:1].upper() + k[2][1:]
        if k[1].startswith("You"):
            goal = f'<div class="goal">{icon("target")}<p><b>By the end you can</b> {k[2]}.</p></div>'
        else:
            facts += f"<div><dt>{k[1]}</dt><dd>{text}</dd></div>"
    return f'<dl class="facts">{facts}</dl>{goal}', body[m.end():]


BOXES = {"study-this": "book-open", "do-this": "list-checks", "youre-ready-when": "flag", "youre-ready-to-move-on-when": "flag"}


def boxes(body):
    """Put the study, exercise and checkpoint parts of a lesson in their own panels."""
    parts = re.split(r'(?=<h2 id=")', body)
    for i, part in enumerate(parts):
        m = re.match(r'<h2 id="([^"]+)">(.*?)</h2>', part, re.S)
        if m and m[1] in BOXES:
            rest = part[m.end():]
            if BOXES[m[1]] == "flag":
                rest = rest.replace("<ul>", '<ul class="todo">', 1)
            parts[i] = f'<section class="panel"><h2 id="{m[1]}">{icon(BOXES[m[1]])}{m[2]}</h2>{rest}</section>'
    return "".join(parts)


def sidebar(current, page_out):
    parts = []
    for name, pages in NAV:
        links = ""
        for p in pages:
            step = p in GUIDE or p in LABS
            data = f' data-page="{p}"{track_of(p)}' if step else ""
            here = ' aria-current="page"' if p == current else ""
            size = f"<small>{length(p)}</small>" if step else ""
            links += (f'<li><a href="{href(p, page_out)}"{data}{here}>{TICK if step else ""}'
                      f'<span>{esc(TITLES[p])}</span>{size}</a></li>')
        is_open = " open" if current in pages else ""
        parts.append(f'<details{is_open}><summary>{name}</summary><ul>{links}</ul></details>')
    return "".join(parts)


def toc(tokens):
    items = "".join(f'<li><a href="#{t["id"]}">{t["name"]}</a></li>' for t in tokens if t["level"] == 2)
    return f'<nav class="toc" aria-label="On this page"><p>In this lesson</p><ul>{items}</ul></nav>' if items else ""


def shell(title, description, content, page_out, page_class, nav, version):
    root = posixpath.relpath(".", posixpath.dirname(page_out) or ".") + "/"
    values = {
        "title": esc(title), "description": esc(description), "content": content, "root": root,
        "class": page_class, "nav": nav, "v": version, "repo": REPO,
        "canonical": URL + re.sub(r"(^|/)index\.html$", r"\1", page_out), "url": URL,
        "roadmap": href("ROADMAP.md", page_out), "labs": href("labs/README.md", page_out),
        "examples": href("examples/README.md", page_out),
    }
    page = (SITE / "layout.html").read_text()
    page = re.sub(r"\{\{icon:([\w-]+)\}\}", lambda m: icon(m[1]), page)
    return re.sub(r"\{\{(\w+)\}\}", lambda m: values[m[1]], page)


def description_of(body):
    for p in re.findall(r"<p>(.*?)</p>", body, re.S):
        text = html.unescape(re.sub(r"<[^>]+>", "", p)).replace("\n", " ").strip()
        if len(text) > 40:
            return text if len(text) < 156 else text[:152].rsplit(" ", 1)[0] + "..."
    return "A free cyber security roadmap with labs and worked examples."


def doc_page(src, version):
    page_out = out_path(src)
    body, tokens = render(src)
    index = search_rows(src, body, page_out)
    description = description_of(no_strip(body))
    intro, body = meta_strip(body)
    body = fix_links(boxes(body), src, page_out)
    intro = fix_links(intro, src, page_out)
    section = next(name for name, pages in NAV if src in pages)
    i = PAGES.index(src)
    pager = ""
    if i > 0:
        pager += f'<a class="prev" href="{href(PAGES[i-1], page_out)}">{icon("arrow-left")}<span><small>Previous</small>{esc(TITLES[PAGES[i-1]])}</span></a>'
    if i + 1 < len(PAGES):
        pager += f'<a class="next" href="{href(PAGES[i+1], page_out)}"><span><small>Next</small>{esc(TITLES[PAGES[i+1]])}</span>{icon("arrow-right")}</a>'
    code = ""
    if src in LABS:
        folder = posixpath.dirname(src)
        code = f'<p class="getcode"><a class="btn" href="{REPO}/tree/main/{folder}">{icon("github-logo")}Get the lab files</a></p>'
    done = ""
    if src in GUIDE or src in LABS:
        after = PAGES[i + 1]
        done = (f'<section class="finish"><div><h2>Finished this {"lab" if src in LABS else "module"}?</h2>'
                f'<p class="after">Next: {esc(TITLES[after])}</p></div>'
                f'<a class="btn primary" data-finish="{src}" href="{href(after, page_out)}">Complete and continue{icon("arrow-right")}</a>'
                f'<button class="undo" data-undo="{src}" hidden>Mark as not finished</button></section>')
    heading = title_of(src)
    where = f'<span>{section}</span>' + (f'<span>{label(src)}</span>' if label(src) else "")
    content = (
        f'<article class="doc"><header class="lesson"><p class="crumb">{where}</p><h1>{esc(TITLES[src])}</h1>{intro}{code}</header>'
        f'<div class="prose">{body}</div>{done}'
        f'<nav class="pager" aria-label="Pages">{pager}</nav>'
        f'<p class="edit"><a href="{REPO}/edit/main/{src}">Suggest a fix for this page</a></p></article>{toc(tokens)}')
    page = shell(f"{heading} | Cyber Security Roadmap", description, content, page_out,
                 "is-doc", sidebar(src, page_out), version)
    return page_out, page, index


def search_rows(src, body, page_out):
    rows, url = [], re.sub(r"(^|/)index\.html$", r"\1", page_out)
    pieces = re.split(r'<h[23] id="([^"]+)">(.*?)</h[23]>', body)
    clean = lambda x: re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", x))).strip()
    rows.append([TITLES[src], "", url, clean(pieces[0])[:600]])
    for anchor, heading, text in zip(pieces[1::3], pieces[2::3], pieces[3::3]):
        rows.append([TITLES[src], clean(heading), f"{url}#{anchor}", clean(text)[:600]])
    return rows


def home(version):
    out = "index.html"
    tabs = panels = ""
    for i, (name, weeks, target, anchor) in enumerate(ROUTES):
        total = sum(weeks)
        tabs += (f'<button role="tab" id="t{i}" aria-controls="p{i}" aria-selected="{"true" if i == 0 else "false"}"'
                 f'{"" if i == 0 else " tabindex=-1"}>{name}</button>')
        start, rows = 1, ""
        for (phase, _, _), n in zip(PHASES, weeks):
            when = f"Weeks {start} to {start + n - 1}"
            rows += (f'<li style="--s:{(start - 1) / total:.4f};--w:{n / total:.4f}"><span>{phase}</span>'
                     f'<small>{when}</small><i></i></li>')
            start += n
        panels += (f'<div role="tabpanel" id="p{i}" aria-labelledby="t{i}"{"" if i == 0 else " hidden"}>'
                   f'<p class="total"><b>{total}</b> weeks</p><ol>{rows}</ol>'
                   f'<a class="more" href="{href(target, out)}#{anchor}">See this plan week by week{icon("arrow-right")}</a></div>')
    phases = ""
    for n, (name, text, idx) in enumerate(PHASES):
        rows = "".join(
            f'<li><a href="{href(p, out)}" data-page="{p}"{track_of(p)}>{TICK}<span>{esc(TITLES[p])}</span>'
            f'<small>{icon("flask" if p in LABS else "book-open")}{label(p)}</small><small>{"" if p in LABS else length(p)}</small></a></li>'
            for p in steps(idx))
        nlabs = sum(p in LABS for p in steps(idx))
        facts = f"{len(idx)} modules" + (f", {nlabs} labs" if nlabs else "")
        times = [hours(GUIDE[i]) for i in idx]
        if name != "Pick one track" and all(times):
            facts += f", {sum(t[0] for t in times)} to {sum(t[1] for t in times)} hours"
        phases += (f'<details class="part"{" open" if n == 0 else ""}><summary><span><b>{name}</b><span>{text}</span></span>'
                   f'<small>{facts}</small></summary><ol>{rows}</ol></details>')
    tracks = ""
    for i, n, d, idx in TRACKS:
        mods = "".join(f'<a href="{href(GUIDE[m], out)}">{esc(TITLES[GUIDE[m]])}</a>' for m in idx)
        tracks += (f'<li>{icon(i)}<div><h3>{n}</h3><p>{d}</p><p class="mods">{mods}</p></div>'
                   f'<button class="btn pick" data-track="{slug(n)}" aria-pressed="false" aria-label="Choose {n}">Choose</button></li>')
    examples = "".join(f'<li><a href="{href(p, out)}">{esc(TITLES[p])}{icon("arrow-right")}</a></li>' for p in EXAMPLES)
    tests = sum(p.read_text().count("def test_") for p in (ROOT / "labs").glob("*/test_lab.py"))
    values = dict(tabs=tabs, panels=panels, phases=phases, tracks=tracks, examples=examples,
                  tests=str(tests), modules=str(len(GUIDE)), nlabs=str(len(LABS)),
                  nexamples=str(len(EXAMPLES)), setup=href("SETUP.md", out), legal=href("LEGAL-AND-ETHICS.md", out),
                  skills=href("SKILLS-MATRIX.md", out), pentest=href(EXAMPLES[1], out))
    text = re.sub(r"\{\{icon:([\w-]+)\}\}", lambda m: icon(m[1]), (SITE / "home.html").read_text())
    content = re.sub(r"\{\{(\w+)\}\}", lambda m: values[m[1]], text)
    return shell("Cyber Security Roadmap: get ready for your first security job",
                 "A free, week by week cyber security roadmap with runnable labs, worked examples and six career tracks.",
                 content, out, "is-home", sidebar(None, out), version)


def main():
    if OUT.exists():
        shutil.rmtree(OUT)
    (OUT / "assets").mkdir(parents=True)
    css = (SITE / "style.css").read_text()
    css += re.sub(r"\.code \{ background: #\w+;?", ".code {", HtmlFormatter(style="xcode").get_style_defs(".code"))
    dark = HtmlFormatter(style="github-dark").get_style_defs('[data-theme="dark"] .code')
    css += "\n@media screen {\n" + "\n".join(l for l in dark.splitlines() if l.startswith("[data-theme") and "background: #0d1117" not in l) + "\n}\n"
    js = (SITE / "app.js").read_text()
    version = hashlib.sha256((css + js).encode()).hexdigest()[:8]
    (OUT / "assets/style.css").write_text(css)
    (OUT / "assets/app.js").write_text(js)
    for f in ("geist.woff2", "geist-mono.woff2", "geist-LICENSE.txt", "favicon.svg", "social.png"):
        if (SITE / "assets" / f).exists():
            shutil.copy(SITE / "assets" / f, OUT / "assets" / f)
    (OUT / ".nojekyll").touch()
    rows = []
    for src in PAGES:
        path, page, index = doc_page(src, version)
        (OUT / path).parent.mkdir(parents=True, exist_ok=True)
        (OUT / path).write_text(page)
        rows += index
    (OUT / "index.html").write_text(home(version))
    (OUT / "assets/search.json").write_text(json.dumps(rows, ensure_ascii=False, separators=(",", ":")))
    missing = f'<article class="doc"><h1>That page isn\'t here</h1><div class="prose"><p>It may have moved. Try the search, or go back to <a href="{URL}">the start</a>.</p></div></article>'
    page = shell("Page not found", "Page not found", missing, "404.html", "is-doc", sidebar(None, "404.html"), version)
    page = re.sub(r'(href|src|data-root)="(?!https?:|#|data:|mailto:)(?:\./)?([^"]*)"', rf'\1="{URL}\2"', page)
    (OUT / "404.html").write_text(page)
    urls = [""] + [re.sub(r"(^|/)index\.html$", r"\1", out_path(p)) for p in PAGES]
    (OUT / "sitemap.xml").write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'
        + "".join(f"<url><loc>{URL}{u}</loc></url>" for u in urls) + "</urlset>\n")
    for path in OUT.rglob("*.html"):
        ids = re.findall(r'<(?!svg|g |path|marker|defs|rect|line)[a-z0-9]+ [^>]*?\bid="([^"]+)"', path.read_text())
        twice = {i for i in ids if ids.count(i) > 1}
        if twice:
            raise SystemExit(f"{path}: these ids appear twice: {twice}")
    print(f"Built {len(PAGES) + 1} pages")


if __name__ == "__main__":
    main()
