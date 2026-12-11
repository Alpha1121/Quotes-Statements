import json, re, html, pathlib
base = pathlib.Path.home() / 'workspace/quotes-and-statements-site'
d = json.load(open(base / 'source.json'))
texts = []
for c in d.get('body', {}).get('content', []):
    p = c.get('paragraph')
    if p:
        t = ''.join(e.get('textRun', {}).get('content', '') for e in p.get('elements', [])).strip()
        if t:
            texts.append(t)
entries = []
cur = None
for t in texts[1:]:
    if re.match(r'(Quote|Statement)\s*\(?\d+', t, re.I):
        if cur:
            entries.append(cur)
        cur = {'head': t, 'body': []}
    elif t.startswith('—'):
        continue
    elif cur is not None:
        cur['body'].append(t)
if cur:
    entries.append(cur)
closing = []
if entries and len(entries[-1]['body']) >= 2 and entries[-1]['body'][-1].startswith('æ ='):
    closing = entries[-1]['body'][-2:]
    entries[-1]['body'] = entries[-1]['body'][:-2]
cards = []
for e in entries:
    kind = 'statement' if e['head'].lower().startswith('statement') else 'quote'
    body = '<br><br>'.join(html.escape(x) for x in e['body'])
    cards.append(f'<article class="card {kind}" data-kind="{kind}"><div class="meta">{html.escape(e["head"])}</div><p>{body}</p></article>')
site = """<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Quotes and Statements — Amogh Sinha</title>
<style>
:root{--bg:#0b0e13;--card:#141922;--text:#e8e4d8;--muted:#9aa3b2;--gold:#c9a86a;--cyan:#7fd4c1}
*{box-sizing:border-box}body{margin:0;background:radial-gradient(1000px 600px at 50% -10%,#1c2636,var(--bg));color:var(--text);font-family:Georgia,'Times New Roman',serif}
header{max-width:860px;margin:0 auto;padding:72px 24px 24px;text-align:center}
h1{font-size:clamp(36px,7vw,64px);font-weight:400;margin:0 0 12px;letter-spacing:.02em}
.sub{color:var(--muted);font-family:system-ui,sans-serif;line-height:1.6}
.hero{font-size:clamp(20px,3.5vw,28px);font-style:italic;color:var(--gold);margin:36px auto;max-width:680px;line-height:1.5}
nav{display:flex;gap:10px;justify-content:center;margin:28px 0 8px;font-family:system-ui,sans-serif}
button{background:transparent;color:var(--text);border:1px solid #334155;border-radius:999px;padding:9px 18px;cursor:pointer}
button.active{border-color:var(--gold);color:var(--gold)}
main{max-width:860px;margin:0 auto;padding:24px;display:grid;gap:18px}
.card{background:linear-gradient(180deg,#171e2a,var(--card));border:1px solid #263244;border-radius:18px;padding:26px 28px}
.card.statement{border-left:3px solid var(--cyan)}.card.quote{border-left:3px solid var(--gold)}
.meta{font-family:system-ui,sans-serif;font-size:12px;letter-spacing:.14em;text-transform:uppercase;color:var(--muted);margin-bottom:12px}
.card p{font-size:19px;line-height:1.65;margin:0}
footer{text-align:center;color:var(--muted);padding:48px 24px 72px;font-style:italic;line-height:1.8}
.hidden{display:none}
</style></head><body>
<header><h1>Quotes and Statements</h1><div class="sub">Amogh Sinha · notes kept from 2021, mostly after midnight</div>
<div class="hero">“When the outside world ceased to make sense, I looked inside to find meaning.”</div>
<nav><button class="active" data-f="all">All</button><button data-f="quote">Quotes</button><button data-f="statement">Statements</button></nav></header>
<main>""" + ''.join(cards) + """</main>
<footer>""" + '<br>'.join(html.escape(x) for x in closing) + """<br><br>The difference is in the structure of the loop, not in the light.</footer>
<script>
document.querySelectorAll('nav button').forEach(b=>b.onclick=()=>{document.querySelectorAll('nav button').forEach(x=>x.classList.remove('active'));b.classList.add('active');const f=b.dataset.f;document.querySelectorAll('.card').forEach(c=>c.classList.toggle('hidden',f!=='all'&&c.dataset.kind!==f));});
</script></body></html>"""
(base / 'index.html').write_text(site)
(base / 'README.md').write_text('# Quotes and Statements\n\nA small static site built from Amogh Sinha\'s Google Doc "Quotes and statements": numbered quotes and statements kept from 2021 onward.\n\nOpen `index.html` in a browser. No build step.\n')
print(base / 'index.html', len(site), len(entries))
