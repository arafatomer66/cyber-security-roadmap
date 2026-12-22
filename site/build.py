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
    ("shield-check", "Blue team", "Watch, investigate, respond", "guide/11-incident-response.md"),
    ("sword", "Red team", "Test systems with permission, then report", "guide/13-penetration-testing.md"),
    ("code", "AppSec", "Help developers ship safer code", "guide/15-appsec-and-devsecops.md"),
    ("cloud", "Cloud security", "Permissions, guardrails, automation", "guide/16-cloud-security.md"),
    ("scales", "Risk and compliance", "Turn findings into decisions", "guide/18-grc.md"),
    ("robot", "AI security", "Break and protect AI apps and agents", "guide/17-ai-security.md"),
]


def title_of(path):
    return (ROOT / path).read_text().split("\n", 1)[0].lstrip("# ").strip()


GUIDE = [str(p.relative_to(ROOT)) for p in sorted((ROOT / "guide").glob("*.md"))]
LABS = [str(p.relative_to(ROOT)) for p in sorted((ROOT / "labs").glob("*/README.md"))]
EXAMPLES = [str(p.relative_to(ROOT)) for p in sorted((ROOT / "examples").glob("0*.md"))]
NAV = [("Start here", ["SETUP.md", "ROADMAP.md", "SKILLS-MATRIX.md", "LEGAL-AND-ETHICS.md"])]
NAV += [(name, [GUIDE[i] for i in idx]) for name, _, idx in PHASES]
NAV += [
    ("Labs", ["labs/README.md"] + LABS),
    ("Worked examples", ["examples/README.md"] + EXAMPLES),
    ("Reference", ["PROJECTS.md", "CERTIFICATIONS.md", "INTERVIEW.md", "RESOURCES.md", "GLOSSARY.md"]),
]
NAV = [(name, [p for p in pages if (ROOT / p).exists()]) for name, pages in NAV]
PAGES = [p for _, pages in NAV for p in pages]
TITLES = {p: re.sub(r"^(Example|Lab) (\d+): ", r"\2. ", title_of(p)) for p in PAGES}
TITLES.update({"labs/README.md": "All labs", "examples/README.md": "All examples"})


def out_path(md):
    return md[:-9] + "index.html" if md.endswith("README.md") else md[:-3] + ".html"


def href(target, page_out):
    """Relative link from one output page to another source page."""
    path = posixpath.relpath(out_path(target), posixpath.dirname(page_out) or ".")
    return re.sub(r"(^|/)index\.html$", r"\1", path) or "./"


def icon(name):
    svg = (SITE / "assets/icons" / f"{name}.svg").read_text()
    return svg.replace("<svg ", '<svg class="i" aria-hidden="true" ', 1)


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
    """Turn the first '> **Time:** ...' line of a module into a tidy strip."""
    m = re.match(r"\s*<blockquote>\s*<p>(.*?)</p>\s*</blockquote>", body, re.S)
    if not m or "<strong>Time:</strong>" not in m[1]:
        return body
    items = []
    for part in re.split(r"\s+·\s+", m[1].strip()):
        k = re.match(r"<strong>(.*?):</strong>\s*(.*)", part, re.S)
        if k:
            items.append(f"<div><dt>{k[1]}</dt><dd>{k[2][:1].upper() + k[2][1:]}</dd></div>")
    return f'<dl class="meta">{"".join(items)}</dl>' + body[m.end():]


def sidebar(current, page_out):
    parts = []
    for name, pages in NAV:
        links = "".join(
            f'<li><a href="{href(p, page_out)}" data-page="{p}"'
            f'{" aria-current=page" if p == current else ""}>{esc(TITLES[p])}{icon("check")}</a></li>'
            for p in pages)
        is_open = " open" if current in pages or name == "Start here" else ""
        parts.append(f"<details{is_open}><summary>{name}</summary><ul>{links}</ul></details>")
    return "".join(parts)


def toc(tokens):
    items = "".join(f'<li><a href="#{t["id"]}">{t["name"]}</a></li>' for t in tokens if t["level"] == 2)
    return f'<nav class="toc" aria-label="On this page"><p>On this page</p><ul>{items}</ul></nav>' if items else ""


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
    body = fix_links(meta_strip(body), src, page_out)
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
        done = f'<button class="btn done" data-done="{src}" aria-pressed="false">{icon("check")}<span>Mark as done</span></button>'
    heading = title_of(src)
    content = (
        f'<article class="doc"><p class="crumb">{section}</p><h1>{esc(heading)}</h1>{code}'
        f'<div class="prose">{body}</div>'
        f'<footer class="end">{done}<a class="edit" href="{REPO}/edit/main/{src}">Suggest a fix</a></footer>'
        f'<nav class="pager" aria-label="Pages">{pager}</nav></article>{toc(tokens)}')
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
    for name, text, idx in PHASES:
        links = "".join(
            f'<li><a href="{href(GUIDE[i], out)}" data-page="{GUIDE[i]}"><b>{i:02}</b>'
            f'<span>{esc(TITLES[GUIDE[i]].split(". ", 1)[1])}</span>{icon("check")}</a></li>' for i in idx)
        phases += f'<section class="phase"><div><h3>{name}</h3><p>{text}</p></div><ol>{links}</ol></section>'
    tracks = "".join(f'<li><a href="{href(t, out)}">{icon(i)}<span><b>{n}</b>{d}</span></a></li>' for i, n, d, t in TRACKS)
    labs = "".join(
        f'<li><a href="{href(p, out)}" data-page="{p}"><b>{i}</b><span>{esc(TITLES[p].split(". ", 1)[1])}</span>{icon("check")}</a></li>'
        for i, p in enumerate(LABS, 1))
    examples = "".join(f'<li><a href="{href(p, out)}">{esc(TITLES[p].split(". ", 1)[1])}{icon("arrow-right")}</a></li>' for p in EXAMPLES)
    tests = sum(p.read_text().count("def test_") for p in (ROOT / "labs").glob("*/test_lab.py"))
    values = dict(tabs=tabs, panels=panels, phases=phases, tracks=tracks, labs=labs, examples=examples,
                  tests=str(tests), modules=str(len(GUIDE)), nlabs=str(len(LABS)),
                  setup=href("SETUP.md", out), legal=href("LEGAL-AND-ETHICS.md", out),
                  skills=href("SKILLS-MATRIX.md", out), pentest=href(EXAMPLES[1], out))
    content = re.sub(r"\{\{(\w+)\}\}", lambda m: values[m[1]], (SITE / "home.html").read_text())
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
