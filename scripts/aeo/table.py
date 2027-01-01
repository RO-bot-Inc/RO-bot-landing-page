# Prints the results table for docs/seo/aeo-tracker.md.
# usage (from the website repo root): python3 scripts/aeo/table.py docs/seo/aeo-raw/2026-12
import json, re, sys, os
D = sys.argv[1]
V = ['Xtime','Dealer-FX','myKaarma','Kimoby','TruVideo','Dealerlogix','AutoVitals','AutoPoint','Affinitiv','CDK','Reynolds','Dealertrack','Tekion','Tekmetric','Shopmonkey','Mitchell 1','Podium','Numa','Stella','Impel','PencilWrench','ProScribe','WarrantyWriter','Bayworks','CCC Copilot','Otto','LugnutAI','Onramp','Armatus','Bolt On','Updatepromise','Flyntlok','Lumina']
RX = {k: re.compile(k.replace(' ', ' ?').replace('-', '-?'), re.I) for k in V}
RX.update({'CCC Copilot': re.compile('ccc ?copilot', re.I), 'Otto': re.compile(r'\botto\b', re.I), 'Stella': re.compile(r'stella ?auto', re.I), 'Numa': re.compile(r'\bnuma\b', re.I), 'Lumina': re.compile(r'\blumina\b', re.I)})
qs = dict(l.split('|', 1) for l in open(os.path.join(os.path.dirname(__file__), 'questions.txt')).read().strip().split('\n'))
CHIP = r'(?m)^TenthGear( \+ ?\d+)?$'
def load(t, n):
    r = json.load(open(f'{D}/{t}-{n}.json')); b = r['body']; return r, b[b.rfind(r['q']) + len(r['q']):]
def tg(t, n):
    r, a = load(t, n)
    urls = [u for u in r['links'] if 'tenthgear.ai' in u]
    # only Gemini shows sources as bare chips; in ChatGPT a line with just our name is a list entry
    named = bool(re.search(r'(?i)tenth ?gear', re.sub(CHIP, '', a) if t == 'gemini' else a))
    cited = bool(urls) or (t == 'gemini' and bool(re.search(CHIP, a)))
    s = ' + '.join(x for x, ok in (('named', named), ('cited', cited)) if ok) or '-'
    paths = sorted({re.sub(r'\?.*', '', u).replace('https://', '').replace('www.', '') for u in urls})
    return s + (f" ({', '.join(paths)})" if paths else '')
def names(t, n):
    a = re.sub(CHIP, '', load(t, n)[1])
    return ', '.join(k for k in V if RX[k].search(a)) or '(none)'
def cites(n):
    hs = []
    for u in load('chatgpt', n)[0]['links']:
        m = re.match(r'https?://(www\.)?([^/]+)', u)
        if m and 'utm_source=chatgpt' in u and m.group(2) not in hs: hs.append(m.group(2))
    return ', '.join(hs[:6]) or '-'
print('| # | Question | TenthGear: ChatGPT | TenthGear: Gemini | Others named: ChatGPT / Gemini | ChatGPT cited |')
print('|---|---|---|---|---|---|')
for n in range(1, len(qs) + 1):
    print(f"| {n} | {qs[str(n)]} | {tg('chatgpt', n)} | {tg('gemini', n)} | {names('chatgpt', n)} / {names('gemini', n)} | {cites(n)} |")
