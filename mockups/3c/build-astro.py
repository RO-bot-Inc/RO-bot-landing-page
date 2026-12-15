# Converts the 3C board's Main.dc.html (v7, branch feat/3c-page-design, mockups/3c/board/Main.dc.html)
# into the live /3c-story-writer/ page: src/styles/3c.css (scoped under .c3, pruned to the classes the
# page uses), src/data/3c-body.html (page body, read raw by src/pages/3c-story-writer.astro) and
# src/data/3c-faq.json (FAQPage schema). Same method as mockups/mpi/build-astro.py (PR #199).
# Usage: python3 build-astro.py <board Main.dc.html> <website repo root>
# After the first build, the generated files are the source of truth: edit them (or 3c-site.css) by hand
# and do not re-run this over them.
import re, sys, json, html as H
src = open(sys.argv[1]).read(); ROOT = sys.argv[2]
SCOPE = '.c3'
BLOB = {'5617903ae4bbfef120316120fcbf11a2': '/images/3c/step-1-talk.jpg',
        'd02446da5a0e90a4af5c7c64d130fe86': '/images/3c/step-2-guide-me.jpg',
        '483365d9649f4a4ce23af47b682ab75b': '/images/3c/step-3-warranty-admin.jpg'}

def sub1(old, new, s):
    assert s.count(old) == 1, ('expected exactly one match', old[:80], s.count(old))
    return s.replace(old, new)

body = src[src.index('<header class="hero'):src.index('<footer')]
for k, v in BLOB.items(): body = body.replace('/_blob/' + k, v)
assert '/_blob/' not in body, 'unmapped blob'
# Tanner Neal headshot: the board inlines it; the site already serves it.
body = re.sub(r'src="data:image/webp;base64,[^"]+"', 'src="/images/tanner-neal-headshot.webp"', body)
assert 'data:image' not in body
body = body.replace('<a class="btn" href="#top">', '<a class="btn" href="/book-demo/">')
body = sub1('<a class="more" href="#top">', '<a class="more" href="/mpi/">', body)
body = sub1('<a class="chk" href="#top">', '<a class="chk" href="/warranty-story-checker/">', body)

# The problem: the board's three tiles had no confirmed source. Replaced with Dave's picks (Notion Stats DB, 2026-12-15).
stats_old = body[body.index('<div class="stats">'):body.index('</div>\n  </div>\n</section>', body.index('<div class="stats">'))]
STATS = ('<div class="stats">\n'
 '      <div class="stat"><div class="n"><small>Median</small>10%</div><div class="l">of warranty claims are rejected, across 604 companies in every industry, not only car dealers.'
 ' <a class="src" href="https://annata.net/warranty-claim-management-mixed-fleet-heavy-equipment/" target="_blank" rel="noopener">APQC benchmark, via Annata, 2026</a></div></div>\n'
 '      <div class="stat qs"><div class="n">&ldquo;Low-hanging fruit for a chargeback&rdquo;</div><div class="l">is how dealer attorney Savannah N. Criado describes missing details and other technical errors on warranty claims.'
 ' <a class="src" href="https://www.se-fi.com/post/in-the-news-dealer-attorneys-warn-of-rising-warranty-audits" target="_blank" rel="noopener">StoneEagle, 2026</a></div></div>\n'
 '    ')
body = body.replace(stats_old, STATS)
# Why TenthGear: the $1.9M tile is our own average of NADA's national total.
body = sub1('<p>Every year, at the average US dealership (NADA Data 2025). Each claim gets paid only if it holds up.</p>',
  '<p>A year in warranty labor and parts, averaged across the 16,990 US franchised dealers in '
  '<a class="src" href="https://www.nada.org/media/4695" target="_blank" rel="noopener">NADA Data 2025</a>. Each claim gets paid only if it holds up.</p>', body)
# Guide me went live on customer-pay lines 2026-12-07 (product-facts.md); the board predates it.
body = sub1('On phones, for diagnostic warranty lines.', 'Works on warranty and customer-pay lines.', body)
body = sub1('and when the six warranty criteria are covered, Write Story runs as usual.</div>',
  'and when the six warranty criteria are covered, Write Story runs as usual. Customer-pay lines have their own Guide me, on a phone or a laptop: '
  'one screen of choices built from the vehicle and the complaint, where the tech taps what is true.</div>', body)
# The footnote backed the removed $200K tile.
body = re.sub(r'<section class="fns">.*?</section>', '', body, flags=re.S)
assert 'source to confirm' not in body and '$200K' not in body and '12%' not in body

body = re.sub(r'<!--.*?-->', '', body, flags=re.S)
body = re.sub(r'\n\s*\n+', '\n', body)
open(f'{ROOT}/src/data/3c-body.html', 'w').write(body.strip() + '\n')

faq = []
for q, a in re.findall(r'<summary>(.*?)</summary>\s*<div class="ans">(.*?)</div></details>', body, flags=re.S):
    faq.append({"@type": "Question", "name": H.unescape(re.sub('<[^>]+>', '', q)).strip(),
                "acceptedAnswer": {"@type": "Answer", "text": re.sub(r'\s+', ' ', H.unescape(re.sub('<[^>]+>', ' ', a)).replace('\xa0', ' ')).strip()}})
assert faq, 'no FAQ found'
json.dump({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": faq}, open(f'{ROOT}/src/data/3c-faq.json', 'w'), indent=1)

css = src[src.index('<style>') + 7:src.index('</style>')]
css = re.sub(r'/\*.*?\*/', '', css, flags=re.S)
used = set()
for c in re.findall(r'class="([^"]*)"', body): used.update(c.split())
def blocks(t):
    out = []; i = 0; n = len(t)
    while i < n:
        j = t.find('{', i)
        if j < 0: break
        d = 0; k = j
        while k < n:
            if t[k] == '{': d += 1
            elif t[k] == '}':
                d -= 1
                if d == 0: break
            k += 1
        out.append((t[i:j].strip(), t[j + 1:k])); i = k + 1
    return out
def sel_ok(sel):
    return all(c in used for c in re.findall(r'\.(-?[_a-zA-Z][\w-]*)', re.sub(r'\[[^\]]*\]', '', sel)))
def scope(sel):
    sel = sel.strip()
    if sel in (':root', 'html', 'body') or sel.startswith(':root'): return SCOPE
    if sel.startswith('body '): return SCOPE + ' ' + sel[5:]
    return SCOPE + ' ' + sel
KF = {}
def walk(t):
    out = []
    for head, inner in blocks(t):
        if head.startswith('@keyframes'): KF[head.split()[1]] = f'{head}{{{inner}}}'; continue
        if head.startswith('@media') or head.startswith('@supports'):
            r = walk(inner)
            if r: out.append(f'{head}{{{r}}}')
            continue
        if head.startswith('@'): continue
        sels = [x for x in head.split(',') if x.strip() and sel_ok(x)]
        if not sels: continue
        out.append(','.join(scope(x) for x in sels) + '{' + inner.strip() + '}')
    return '\n'.join(out)
rules = walk(css)
names = set(re.findall(r'animation(?:-name)?\s*:\s*([\w-]+)', rules))
for m in re.findall(r'animation\s*:[^;}]*', rules): names.update(re.findall(r'[\w-]+', m))
kfs = '\n'.join(v for k, v in KF.items() if k in names)
open(f'{ROOT}/src/styles/3c.css', 'w').write('/* Generated from the design board by mockups/3c/build-astro.py. Hand edits go in 3c-site.css. */\n' + rules + '\n' + kfs + '\n')
print('body', len(body), 'css', len(rules) + len(kfs), 'faq', len(faq), 'kf', len([1 for k in KF if k in names]), '/', len(KF))
