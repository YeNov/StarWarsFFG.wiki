"""Render the tutorial into one HTML page for reading offline.

The tutorial lives in the GitHub wiki, which is its own git repo:

    python build-tutorial-preview.py          # from inside this wiki clone

It reads the `Tutorial*.md` pages from that clone and writes `_preview.html`
beside them: every page in order, with a sidebar of contents, styled roughly like
GitHub. Images resolve to the clone's own `images/`, so the page works offline and
before anything is pushed.
"""

from __future__ import annotations

import html
import re
from pathlib import Path

import sys

WIKI = Path(sys.argv[1]).expanduser().resolve() if len(sys.argv) > 1 else Path(__file__).resolve().parent

IMG_RE = re.compile(r"^!\[(.*?)\]\((\S+?)\)\s*$")
SHOT_RE = re.compile(r"<!--\s*SHOT\s+([0-9]{2}-[0-9]{2}[ab]?)[^:]*:\s*(.*?)\s*-->")
SHOT_REUSE_RE = re.compile(r"<!--\s*SHOT:\s*reuse\s+(\S+?)\s*\((.*?)\)\s*-->")


def inline(text: str) -> str:
    """Inline markdown: code, bold, italic, links. Escapes everything else."""
    out, parts = [], re.split(r"(`[^`]+`)", text)
    for part in parts:
        if part.startswith("`") and part.endswith("`") and len(part) > 1:
            out.append(f"<code>{html.escape(part[1:-1])}</code>")
            continue
        chunk = html.escape(part)
        chunk = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", r'<a href="\2">\1</a>', chunk)
        chunk = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", chunk)
        chunk = re.sub(r"(?<![*\w])\*([^*]+)\*(?!\w)", r"<em>\1</em>", chunk)
        out.append(chunk)
    return "".join(out)


def shot_figure(shot_id: str, caption: str) -> str:
    matches = sorted(WIKI.glob(f"images/{shot_id}-*.webp"))
    if not matches:
        return f'<div class="shot-missing">screenshot {html.escape(shot_id)} not captured yet</div>'
    img = matches[0].relative_to(WIKI).as_posix()
    return (
        f'<figure><img src="{img}" alt="{html.escape(caption)}" loading="lazy">'
        f"<figcaption>{inline(caption)}</figcaption></figure>"
    )


def render(md: str) -> str:
    lines, out = md.split("\n"), []
    list_stack: list[str] = []          # open <ul>/<ol> tags, outermost first
    para: list[str] = []
    in_table = False

    def close_para():
        if para:
            out.append(f"<p>{inline(' '.join(para))}</p>")
            para.clear()

    def close_lists(to_depth: int = 0):
        while len(list_stack) > to_depth:
            out.append(f"</{list_stack.pop()}>")

    def close_table():
        nonlocal in_table
        if in_table:
            out.append("</tbody></table>")
            in_table = False

    i = 0
    while i < len(lines):
        raw = lines[i]
        line = raw.strip()

        embedded = IMG_RE.match(line)
        if embedded:
            close_para(); close_lists(); close_table()
            alt, src = embedded.groups()
            # Chapters point at the wiki's raw host; read the local copy instead.
            src = re.sub(r"^https://raw\.githubusercontent\.com/wiki/[^/]+/[^/]+/", "", src)
            out.append(
                f'<figure><img src="{html.escape(src)}" alt="{html.escape(alt)}" loading="lazy">'
                f"<figcaption>{inline(alt)}</figcaption></figure>"
            )
            i += 1
            continue

        shot = SHOT_RE.search(raw) or None
        if shot:
            close_para(); close_lists(); close_table()
            out.append(shot_figure(shot.group(1), shot.group(2)))
            i += 1
            continue
        reuse = SHOT_REUSE_RE.search(raw)
        if reuse:
            close_para(); close_lists(); close_table()
            name = Path(reuse.group(1)).name
            out.append(shot_figure(name[:5], reuse.group(2)))
            i += 1
            continue
        if line.startswith("<!--"):
            i += 1
            continue

        if not line:
            close_para(); close_lists(); close_table()
            i += 1
            continue

        if line.startswith("#"):
            close_para(); close_lists(); close_table()
            level = len(line) - len(line.lstrip("#"))
            out.append(f"<h{level}>{inline(line[level:].strip())}</h{level}>")
            i += 1
            continue

        if line.startswith("---") and set(line) == {"-"}:
            close_para(); close_lists(); close_table()
            out.append("<hr>")
            i += 1
            continue

        if line.startswith("|"):
            close_para(); close_lists()
            cells = [c.strip() for c in line.strip("|").split("|")]
            if not in_table:
                out.append("<table><thead><tr>" + "".join(f"<th>{inline(c)}</th>" for c in cells) + "</tr></thead><tbody>")
                in_table = True
                if i + 1 < len(lines) and set(lines[i + 1].strip()) <= set("|-: "):
                    i += 1
            else:
                out.append("<tr>" + "".join(f"<td>{inline(c)}</td>" for c in cells) + "</tr>")
            i += 1
            continue
        close_table()

        if line.startswith(">"):
            close_para(); close_lists()
            quote = []
            while i < len(lines) and lines[i].strip().startswith(">"):
                quote.append(lines[i].strip().lstrip(">").strip())
                i += 1
            body = []
            for q in quote:
                if q.startswith("- "):
                    body.append(f"<li>{inline(q[2:])}</li>")
                elif q:
                    body.append(f"<p>{inline(q)}</p>")
            joined = "".join(body).replace("<li>", "<ul><li>", 1)
            if "<li>" in joined:
                joined += "</ul>"
            out.append(f"<blockquote>{joined}</blockquote>")
            continue

        bullet = re.match(r"^(\s*)([-*]|\d+\.)\s+(.*)$", raw)
        if bullet:
            close_para()
            indent, marker, text = bullet.groups()
            depth = len(indent) // 2 + 1
            tag = "ol" if marker[0].isdigit() else "ul"
            while len(list_stack) > depth:
                out.append(f"</{list_stack.pop()}>")
            if len(list_stack) < depth:
                out.append(f"<{tag}>")
                list_stack.append(tag)
            # Pull in continuation lines of the same item.
            item = [text]
            while i + 1 < len(lines):
                nxt = lines[i + 1]
                if not nxt.strip() or re.match(r"^\s*([-*]|\d+\.)\s+", nxt) or nxt.strip().startswith("<!--"):
                    break
                if len(nxt) - len(nxt.lstrip()) <= len(indent) and not nxt.startswith(" "):
                    break
                item.append(nxt.strip())
                i += 1
            out.append(f"<li>{inline(' '.join(item))}</li>")
            i += 1
            continue

        close_lists()
        para.append(line)
        i += 1

    close_para(); close_lists(); close_table()
    return "\n".join(out)


CSS = """
:root { --bg:#ffffff; --fg:#1f2328; --muted:#59636e; --line:#d1d9e0; --accent:#0969da;
        --code-bg:#f6f8fa; --quote:#59636e; --sidebar:#f6f8fa; }
@media (prefers-color-scheme: dark) {
  :root { --bg:#0d1117; --fg:#e6edf3; --muted:#9198a1; --line:#3d444d; --accent:#4493f8;
          --code-bg:#151b23; --quote:#9198a1; --sidebar:#151b23; }
}
* { box-sizing:border-box; }
body { margin:0; background:var(--bg); color:var(--fg); font:16px/1.6 -apple-system,"Segoe UI",
       Helvetica,Arial,sans-serif; display:grid; grid-template-columns:280px minmax(0,1fr); }
nav { position:sticky; top:0; align-self:start; max-height:100vh; overflow:auto; padding:24px 16px;
      background:var(--sidebar); border-right:1px solid var(--line); font-size:14px; }
nav h2 { font-size:12px; text-transform:uppercase; letter-spacing:.06em; color:var(--muted); margin:18px 0 8px; }
nav a { display:block; padding:4px 8px; border-radius:6px; color:var(--fg); text-decoration:none; }
nav a:hover { background:var(--bg); color:var(--accent); }
main { padding:32px 40px 96px; max-width:900px; }
article { border-bottom:1px solid var(--line); padding-bottom:40px; margin-bottom:40px; }
h1 { font-size:30px; padding-bottom:.3em; border-bottom:1px solid var(--line); margin-top:8px; }
h2 { font-size:22px; padding-bottom:.3em; border-bottom:1px solid var(--line); margin-top:28px; }
h3 { font-size:17px; margin-top:24px; }
a { color:var(--accent); }
code { background:var(--code-bg); padding:.2em .4em; border-radius:6px; font-size:85%;
       font-family:ui-monospace,SFMono-Regular,Menlo,monospace; }
blockquote { margin:0 0 16px; padding:0 1em; color:var(--quote); border-left:.25em solid var(--line); }
table { border-collapse:collapse; margin:0 0 16px; display:block; overflow:auto; }
th,td { border:1px solid var(--line); padding:6px 13px; text-align:left; vertical-align:top; }
tr:nth-child(2n) td { background:var(--code-bg); }
figure { margin:18px 0; }
figure img { max-width:100%; border:1px solid var(--line); border-radius:6px; display:block; }
figcaption { color:var(--muted); font-size:13px; margin-top:6px; }
.shot-missing { color:var(--muted); font-size:13px; font-style:italic; border:1px dashed var(--line);
                border-radius:6px; padding:10px; margin:18px 0; }
hr { border:0; border-top:1px solid var(--line); margin:24px 0; }
.note { color:var(--muted); font-size:13px; margin-bottom:24px; }
@media (max-width:860px) { body { grid-template-columns:1fr; } nav { position:static; max-height:none; } main { padding:24px 16px 64px; } }
"""


def main() -> None:
    if WIKI is None or not WIKI.exists():
        sys.exit("usage: build-tutorial-preview.py <path-to-wiki-clone>")
    front = WIKI / "Tutorial.md"
    chapters = sorted(p for p in WIKI.glob("Tutorial-*.md"))
    docs = ([front] if front.exists() else []) + chapters
    if not docs:
        sys.exit(f"no Tutorial pages in {WIKI} — is that the wiki clone?")
    out_path = WIKI / "_preview.html"

    toc, body = [], []
    for path in docs:
        md = path.read_text(encoding="utf-8")
        title_match = re.search(r"^#\s+(.*)$", md, re.M)
        title = title_match.group(1) if title_match else path.stem
        anchor = path.stem
        toc.append(f'<a href="#{anchor}">{html.escape(title)}</a>')
        body.append(f'<article id="{anchor}">{render(md)}</article>')

    page = f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Star Wars FFG tutorial — preview</title>
<style>{CSS}</style></head>
<body>
<nav><h2>Tutorial</h2>{''.join(toc)}</nav>
<main>
<p class="note">Local preview built by <code>tools/build-tutorial-preview.py</code>. Screenshots are
embedded in the chapters, so this matches what GitHub renders.</p>
{''.join(body)}
</main></body></html>"""
    out_path.write_text(page, encoding="utf-8")
    print(f"wrote {out_path} ({len(docs)} pages, {len(page) // 1024} KiB)")


if __name__ == "__main__":
    main()
