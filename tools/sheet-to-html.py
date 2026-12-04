#!/usr/bin/env python3
"""Turn a markdown exam sheet into one self-contained HTML page.

Usage: python3 sheet-to-html.py exam-sheet.md exam-sheet.html
Needs the `markdown` package (pip install markdown).

What it does on top of plain markdown:
- a sticky contents sidebar built from the ## and ### headings;
- typesets ASCII notation outside code: -> becomes an arrow, (=>)/(<=) become
  double arrows, <= and >= become inequality signs, Theta(/Omega( become
  Greek letters, eps becomes epsilon;
- a literal * straight after a letter, digit or bracket (O*, c*, n^c*, 3*2)
  stays an asterisk instead of starting italics; **bold** still works;
- forgiving lists: adds the blank line markdown needs before a list and
  widens 2-space nested lists to 4 spaces;
- dark mode, and print styles that start each ## section on a new page.
"""
import re, sys, markdown
from html import escape as html_escape
src = open(sys.argv[1], encoding='utf-8').read().split('\n')
out = []; incode = False
def is_list(l): return re.match(r'^\s*([-*]|\d+\.)\s', l) is not None
for i, line in enumerate(src):
    if line.strip().startswith('```'):
        incode = not incode
        if incode and out and out[-1].strip(): out.append('')
        out.append(line); continue
    if incode: out.append(line); continue
    # nested list: 2-space indent -> 4-space
    m = re.match(r'^( +)([-*]|\d+\.)\s', line)
    if m: line = ' ' * (len(m.group(1)) * 2) + line[len(m.group(1)):]
    # blank line before a list that follows plain text
    if is_list(line) and out and out[-1].strip() and not is_list(out[-1]) and not out[-1].startswith('#') and not re.match(r'^\s', out[-1]):
        out.append('')
    # typography outside code
    parts = re.split(r'(`[^`]*`)', line)
    for k in range(0, len(parts), 2):
        p = parts[k]
        p = re.sub(r'(?<![*\\])(?<=[\w)\]])\*(?!\*)', r'\\*', p)  # literal * after a word (O*, c*, 3*2): not emphasis
        p = p.replace('(=>)', '(⇒)').replace('(<=)', '(⇐)')
        p = re.sub(r'(?<=\s)->(?=\s)', '→', p)
        p = re.sub(r'(?<=\s)<=(?=\s)', '≤', p).replace(' >= ', ' ≥ ')
        p = p.replace('Theta(', 'Θ(').replace('Omega(', 'Ω(').replace(' eps', ' ε').replace('(c* - ε)', '(c* − ε)')
        parts[k] = p
    out.append(''.join(parts))
md = markdown.Markdown(extensions=['tables', 'fenced_code', 'sane_lists', 'toc'], extension_configs={'toc': {'toc_depth': '2-3'}})
body = md.convert('\n'.join(out))
toc = md.toc
css = """
:root{--bg:#fbfaf7;--fg:#1f2328;--muted:#5b6470;--line:#e3e0d8;--card:#ffffff;--accent:#2f5fa7;--code:#f3f1ec;--h2:#7a3e9d}
@media (prefers-color-scheme:dark){:root{--bg:#16181c;--fg:#e6e6e6;--muted:#a0a7b1;--line:#2d3138;--card:#1d2026;--accent:#7fa8ec;--code:#23272e;--h2:#c79ae6}}
*{box-sizing:border-box}
body{margin:0;background:var(--bg);color:var(--fg);font:16px/1.6 -apple-system,BlinkMacSystemFont,"Segoe UI",Helvetica,Arial,sans-serif}
.wrap{display:grid;grid-template-columns:260px minmax(0,1fr);gap:32px;max-width:1180px;margin:0 auto;padding:24px}
nav{position:sticky;top:24px;align-self:start;max-height:calc(100vh - 48px);overflow:auto;font-size:14px;border-right:1px solid var(--line);padding-right:16px}
nav ul{list-style:none;padding-left:0;margin:0}
nav ul ul{padding-left:14px;margin:2px 0 8px}
nav a{color:var(--muted);text-decoration:none;display:block;padding:2px 0}
nav a:hover{color:var(--accent)}
nav>.toc>ul>li>a{color:var(--fg);font-weight:600;margin-top:8px}
main{min-width:0}
h1{font-size:30px;margin:0 0 8px}
h2{font-size:23px;color:var(--h2);border-top:2px solid var(--line);padding-top:24px;margin-top:40px}
h3{font-size:18px;margin-top:28px}
p,li{max-width:78ch}
li{margin:3px 0}
code{background:var(--code);padding:1px 5px;border-radius:4px;font-size:.92em;font-family:ui-monospace,SFMono-Regular,Menlo,monospace}
pre{background:var(--code);padding:14px 16px;border-radius:8px;overflow:auto;border:1px solid var(--line)}
pre code{background:none;padding:0}
table{border-collapse:collapse;margin:12px 0;background:var(--card)}
th,td{border:1px solid var(--line);padding:7px 11px;text-align:left;vertical-align:top}
th{background:var(--code)}
hr{border:none;border-top:1px dashed var(--line);margin:24px 0}
strong{color:var(--fg)}
.updated{color:var(--muted);font-size:13px}
@media (max-width:860px){.wrap{grid-template-columns:1fr}nav{position:static;max-height:none;border-right:none;border-bottom:1px solid var(--line);padding-bottom:12px}}
@media print{nav{display:none}.wrap{display:block;padding:0}body{background:#fff;color:#000;font-size:11pt}h2{page-break-before:always;color:#000}h2:first-of-type{page-break-before:avoid}pre,table{page-break-inside:avoid}}
"""
src_name = html_escape(sys.argv[1].split('/')[-1])
doc = f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>COMP3821 exam sheet</title><style>{css}</style></head>
<body><div class="wrap"><nav><div class="toc">{toc}</div></nav><main>{body}
<p class="updated">Generated from {src_name}. Edit the markdown and regenerate.</p></main></div></body></html>"""
open(sys.argv[2], 'w', encoding='utf-8').write(doc)
print(len(doc))
