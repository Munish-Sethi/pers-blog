"""MkDocs hook: write /llms.txt (https://llmstxt.org) at build time.

Built from the nav and each page's front-matter `description`, so it stays in
step with the site automatically. Pages under interview/ are never listed.
"""
from pathlib import Path

from mkdocs.structure.nav import Section
from mkdocs.structure.pages import Page

_nav = None


def on_nav(nav, config, files):
    global _nav
    _nav = nav
    return nav


def _entry(page: Page) -> str | None:
    if page.file.src_uri.startswith("interview/") or page.is_homepage:
        return None
    desc = (page.meta or {}).get("description", "").strip()
    title = (page.meta or {}).get("title") or page.title
    line = f"- [{title}]({page.canonical_url})"
    return f"{line}: {desc}" if desc else line


def on_post_build(config):
    if _nav is None:
        return
    site = config["site_url"]
    out = [
        f"# {config['site_name']}",
        "",
        f"> {config['site_description'].strip()}",
        "",
        "Written by Munish Sethi, an IT Director with 25+ years in enterprise IT. "
        "Each article documents a real production project: the business problem, "
        "the design and trade-offs, and working code and step-by-step instructions.",
        "",
    ]
    top = [e for e in (_entry(i) for i in _nav.items if isinstance(i, Page)) if e]
    if top:
        out += ["## About", "", *top, ""]
    for item in _nav.items:
        if isinstance(item, Section):
            entries = [e for e in (_entry(c) for c in item.children if isinstance(c, Page)) if e]
            if entries:
                out += [f"## {item.title}", "", *entries, ""]
    out += ["## Optional", "", f"- [Sitemap]({site}sitemap.xml): every page with its last-updated date", ""]
    Path(config["site_dir"], "llms.txt").write_text("\n".join(out), encoding="utf-8")
