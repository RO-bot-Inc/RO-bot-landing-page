#!/usr/bin/env python3
"""Generates the TenthGear vs Pencilwrench design board (Main page + layouts A, B, C)."""
import json, os, datetime
R = os.path.dirname(os.path.abspath(__file__))
P = os.path.join(R, 'project')
IMG = {
    'voice': '/_blob/1418db67d046eda20e84fdd6886b27f5',
    'contra': '/_blob/044830d128bf9656808c056553c24852',
    'bulletin': '/_blob/6745dc69a8ab5b4777e28512005cc17b',
    'printout': '/_blob/811ab4fc3fecd6c19bed4c4a2b822e66',
    'parts': '/_blob/bcfa0082c0ac0589c3c6330531e424aa',
    'grade': '/_blob/768ce67967e2e3af4145cba7a0ffa41d',
}
NAVY, TEAL, TEALL, MUTED, SURF, TEXT, TEXT2, LINE = '#0F2137', '#2A9D8F', '#2DD4BF', '#A0B3C6', '#F7F9FC', '#1b2430', '#5b6470', '#e3e7ec'
GREEN, RED = '#78bc61', '#b9314f'

YES = f'<svg width="24" height="24" viewBox="0 0 24 24" role="img" aria-label="Yes"><circle cx="12" cy="12" r="11" fill="{GREEN}"></circle><path d="M7 12.5l3.2 3.2L17 9" fill="none" stroke="#000" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"></path></svg>'
NO = f'<svg width="24" height="24" viewBox="0 0 24 24" role="img" aria-label="No"><circle cx="12" cy="12" r="11" fill="{RED}"></circle><path d="M8.5 8.5l7 7M15.5 8.5l-7 7" stroke="#fff" stroke-width="2.6" stroke-linecap="round"></path></svg>'

def head(title, w, h):
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>{title}</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=DM+Sans:opsz,wght@9..40,400;9..40,500;9..40,600;9..40,700;9..40,800&amp;display=swap">
<style>
body{{margin:0;background:#fff;color:{TEXT};font-family:"DM Sans",system-ui,-apple-system,"Segoe UI",sans-serif;font-size:16px;line-height:1.55}}
a{{color:inherit;text-decoration:none}}a:hover{{color:{TEAL}}}
h1,h2,h3,p{{margin:0}}h1,h2{{letter-spacing:-.02em;text-wrap:balance}}
details summary{{list-style:none;cursor:pointer}}details summary::-webkit-details-marker{{display:none}}
</style>
</helmet>
'''

def tail(w, h):
    return f'''</x-dc>
<script type="text/x-dc" data-dc-script data-props='{{"$preview":{{"width":{w},"height":{h}}}}}'>
class Component extends DCLogic {{
  renderVals() {{ return {{}}; }}
}}
</script>
</body>
</html>
'''

WRAP = 'max-width:1120px;margin:0 auto;padding:0 32px'
KICK = f'font-size:13px;font-weight:700;color:{TEAL};letter-spacing:.02em;margin-bottom:12px'
H2 = 'font-size:36px;line-height:1.15;font-weight:800'
LEDE = f'font-size:18px;color:{TEXT2};max-width:62ch;margin-top:14px'
BTN = f'display:inline-block;background:{TEAL};color:#fff;font-weight:700;padding:14px 24px;border-radius:8px;font-size:16px'

def nav():
    return f'''<nav style="height:64px;border-bottom:1px solid #1d3550;background:{NAVY};color:#fff">
  <div style="{WRAP};height:100%;display:flex;align-items:center;gap:28px">
    <a href="#top" style="display:flex;align-items:center;gap:10px;font-weight:800;font-size:19px"><span style="width:26px;height:26px;border-radius:6px;background:#fff;display:inline-block"></span>TenthGear</a>
    <div style="display:flex;gap:26px;font-weight:600;font-size:15px;color:{MUTED}"><a href="#top">Product</a><a href="#top">Pricing</a><a href="#top">Free Tools</a><a href="#top">Blog</a><a href="#top">About</a></div>
    <div style="margin-left:auto;display:flex;align-items:center;gap:18px;font-weight:600;font-size:15px"><a href="#top" style="color:{MUTED}">Log In</a><a href="#top" style="background:{TEAL};color:#fff;padding:10px 16px;border-radius:8px;font-weight:700;font-size:14px">Book Your Demo</a></div>
  </div>
</nav>
'''

def hero():
    return f'''<header id="top" style="background:{NAVY};color:#fff;padding:88px 0 96px">
  <div style="{WRAP}">
    <p style="font-size:13px;font-weight:700;color:{TEALL};margin-bottom:12px">Comparison, checked December 7, 2026</p>
    <h1 style="font-size:60px;line-height:1.05;font-weight:800">TenthGear vs Pencilwrench</h1>
    <p style="color:{MUTED};font-size:19px;line-height:1.45;max-width:52ch;margin-top:18px">Pencilwrench builds a repair story from phrases the tech clicks. TenthGear builds it from what the tech says, then questions the gaps before the claim goes in.</p>
    <div style="display:flex;gap:12px;margin-top:28px"><a href="#top" style="{BTN}">Book a Demo</a><a href="#compare" style="display:inline-block;color:#fff;font-weight:700;padding:14px 24px;border-radius:8px;font-size:16px;box-shadow:0 0 0 1.5px rgba(255,255,255,.35)">See the comparison</a></div>
  </div>
</header>
'''

# ---- table data (same as the Astro page) ----
def y(t=''): return ('y', t, False)
def n(t='', star=True): return ('n', t, star)
def x(t): return ('t', t, False)
GROUPS = [
 ('Writing the story', [
   ('How the story gets written', x('The tech talks. TenthGear writes the cause and correction.'), x('The tech points and clicks through a phrase library.')),
   ('Reads like a person wrote it, not stitched from stock phrases', y(), n('Built from "over 46,000 repair phrases"', False)),
   ('Voice input', y('Voice notes feed a guided chat'), y('Voice-to-text, announced January 2026')),
   ('Separate writing for warranty auditors and for customers', y(), n()),
   ('Every story graded A to F before it is sent', y('6 criteria on warranty stories'), n()),
 ]),
 ('Catching problems before the claim', [
   ('Flags required warranty documentation', y(), y('Red warning indicators')),
   ('Asks for what is missing', y('One question at a time, built from the tech’s own notes'), y('A guided checklist')),
   ('Catches notes that contradict each other', y(), n()),
   ('Flags a cause that reads as wear or outside damage', y(), n()),
   ('Leaves open gaps on the line for the advisor and warranty admin', y(), n()),
 ]),
 ('Bulletins, printouts and parts', [
   ('Suggests service bulletins that match the job, any make', y(), n()),
   ('Adds the bulletin’s steps to the tech’s notes', y(), n()),
   ('Reads a photo of a test printout or a bulletin', y(), n()),
   ('Reminds the parts counter to bill one-time-use hardware', y(), n()),
 ]),
 ('Where it runs', [
   ('iPhone and Android apps', y(), n()),
   ('Laptop browser', y(), y('Browser extension for web-based DMSs')),
   ('DMS connection', y('10 DMS platforms'), x('Works alongside your DMS')),
 ]),
 ('Beyond the repair story', [
   ('Voice MPI, inspection video and customer report', y(), n()),
   ('Manager dashboards for each tech’s stories', y(), n()),
 ]),
 ('Where Pencilwrench is ahead', [
   ('Years on the market', x('Newer'), y('Since 2013')),
   ('Heavy-duty truck coverage (DTNA, Kenworth, Peterbilt, Freightliner, Mitsubishi Fuso)', n('Not our focus', False), y()),
   ('Published OEM warranty audit case study', n('Not yet', False), y('West Herr, 150 ROs')),
   ('Tool for the scheduling and BDC team', n('', False), y('Complaints by Pencilwrench')),
 ]),
]

def cell(c, tg):
    kind, t, star = c
    bg = 'background:rgba(42,157,143,.06);' if tg else ''
    out = f'<td style="{bg}text-align:center;padding:14px 10px;vertical-align:middle;width:27%">'
    if kind == 't':
        out += f'<p style="font-size:14px;line-height:1.35">{t}</p>'
    else:
        out += f'<div style="display:flex;justify-content:center;align-items:flex-start;gap:2px">{YES if kind=="y" else NO}' + (f'<span style="font-weight:700;color:{TEXT2};font-size:13px">*</span>' if star else '') + '</div>'
        if t: out += f'<p style="font-size:13px;line-height:1.35;color:{TEXT2};margin-top:4px">{t}</p>'
    return out + '</td>'

def table():
    rows = ''
    for title, rs in GROUPS:
        rows += f'<tr><th colspan="3" scope="colgroup" style="background:{SURF};text-align:left;font-size:12px;font-weight:800;letter-spacing:.06em;text-transform:uppercase;color:{TEXT2};padding:12px 16px;border-top:1px solid {LINE}">{title}</th></tr>\n'
        for label, tg, pw in rs:
            rows += f'<tr style="border-top:1px solid {LINE}"><th scope="row" style="text-align:left;font-weight:600;padding:14px 12px 14px 16px;width:46%;font-size:15px">{label}</th>{cell(tg, True)}{cell(pw, False)}</tr>\n'
    return f'''<div style="background:#fff;border:1px solid {LINE};border-radius:14px;overflow:hidden">
<table style="width:100%;border-collapse:collapse;font-size:15px">
<thead><tr><th scope="col" style="padding:16px 12px;border-bottom:2px solid {LINE}"></th><th scope="col" style="padding:16px 12px;font-size:15px;font-weight:800;color:{TEAL};border-bottom:2px solid {LINE}">TenthGear</th><th scope="col" style="padding:16px 12px;font-size:15px;font-weight:800;border-bottom:2px solid {LINE}">Pencilwrench</th></tr></thead>
<tbody>
{rows}</tbody>
</table>
</div>
<p style="font-size:13px;color:{TEXT2};margin-top:14px;max-width:90ch">* Not listed on pencilwrench.com, its Digital Writing Assistant page, StoneEagle's Pencilwrench page, or the January 2026 Flex Story announcement, checked December 7, 2026. If Pencilwrench offers it, email hello@tenthgear.ai and we will correct this page.</p>
'''

STRENGTHS = [
 ('A technician’s tool, since 2013', 'Joe McCue, a former technician turned general manager, created Pencilwrench in 2013. StoneEagle bought it in 2023 and still sells it to dealers.'),
 ('A deep OEM phrase library', 'Over 46,000 repair phrases, maintenance stories "in the exact nomenclature found inside factory maintenance booklets," and recall stories that make it "easy to claim correct labor operations."'),
 ('Heavy-duty trucks', 'Over 30,000 components covering DTNA, Kenworth, Peterbilt, Freightliner and Mitsubishi Fuso. TenthGear is built for franchise auto dealers.'),
 ('An audit on the record', 'StoneEagle’s West Herr case study: "150 repair orders reviewed. Not one story was questioned." TenthGear has no published audit case study yet.'),
 ('Predictable wording', 'Every sentence comes from the phrase library, so wording is consistent from tech to tech. The trade-off: stories can read like they were assembled, because they were.'),
 ('A tool for the scheduling desk', 'Complaints by Pencilwrench "extends the tool’s point-and-click workflow to your service scheduling team." TenthGear has nothing like it for the BDC.'),
]

FEATS = [
 ('voice', 'Techs talk. They don’t click.', 'A tech fires off what they found as voice notes, in their own words, between jobs. Guide me reads those notes first and asks only about what is still missing.', 'Pencilwrench: the tech points and clicks through phrases. Voice-to-text was announced in January 2026.', 'Three technician voice notes on a repair line'),
 ('contra', 'Catches notes that contradict each other', 'A code for cylinder 3 and a coil replaced on cylinder 4. TenthGear quotes both notes back and asks which is right, before the story is written. An auditor would have caught it after.', 'Pencilwrench: red indicators flag required documentation. Checking notes against each other is not listed.', 'TenthGear asking which cylinder the misfire and coil were on'),
 ('bulletin', 'Finds the bulletin for you', 'Once the notes say what the tech found, TenthGear checks the bulletins manufacturers file with NHTSA for that vehicle, any make, and asks if one applies. Tick it, and its steps can go straight into the notes.', 'Pencilwrench: bulletin search is not listed.', 'TenthGear asking whether service bulletin 25-2112 applies'),
 ('printout', 'Snap the printout instead of typing it', 'When the chat asks what a test showed, the tech photographs the printout. TenthGear lists every line it read, the tech unticks anything wrong, and the readings go in word for word.', 'Pencilwrench: photo input is not listed.', 'Lines read from a battery test printout photo'),
 ('grade', 'Grades every story before it goes in', 'Each warranty story is graded A to F on the six things an auditor checks, from complaint verification to final verification. The tech sees what is weak while the car is still in the bay.', 'Pencilwrench: story grading is not listed.', 'TenthGear story grade card, overall A'),
 ('parts', 'Gets one-time-use hardware billed', 'Axle nuts, cotter pins, bolts that can’t be reused. When the job calls for them, TenthGear asks, and offers the tech a one-tap note asking the parts counter to make sure they are billed.', 'Pencilwrench: not listed.', 'Message to parts card naming an axle nut'),
]

FAQS = [
 ('What is the difference between TenthGear and Pencilwrench?', 'Both help dealership technicians write warranty repair stories (complaint, cause, correction). Pencilwrench is a point-and-click tool: the tech builds the story from a library of over 46,000 repair phrases. TenthGear is voice-first: the tech talks, a guided chat asks for the facts a warranty auditor looks for, and TenthGear writes the story and grades it A to F before it is sent.'),
 ('Is TenthGear a good Pencilwrench alternative?', 'Yes, for a service department that wants techs talking instead of clicking. TenthGear also catches notes that contradict each other, suggests service bulletins that match the job, reads photos of test printouts, and reminds the parts counter to bill one-time-use hardware. Pencilwrench is the better fit for heavy-duty truck dealers, and for a store that wants every story built from a fixed phrase list.'),
 ('Does Pencilwrench use AI?', 'Pencilwrench describes itself as "Automotive’s premier point &amp; click tool" with a knowledge base of repair phrases. Its public pages and its January 2026 Flex Story announcement do not mention AI (checked December 7, 2026).'),
 ('Does Pencilwrench have voice input?', 'StoneEagle announced voice-to-text for Pencilwrench in January 2026, as part of the Flex Story release, "simplifying the capture of diagnostic findings." In TenthGear, voice is the main way in: the tech’s voice notes feed a guided chat that asks only for what is still missing, then TenthGear writes the story.'),
 ('Can TenthGear make up details in a story?', 'No. TenthGear never adds a fault code, part number or reading the tech did not give. When a guided question needs a number, the tech says it or answers "Did not measure." Three settings control how much professional phrasing the writer adds: Strict, Standard and Enhanced. Strict states only what the tech said.'),
 ('Does TenthGear work with our DMS?', 'TenthGear integrates with ten DMS platforms: Auto/Mate, Tekion, CDK, Reynolds, Dealertrack, PBS, Quorum, Autosoft, DealerBuilt and Dominion. AI Story Writer can be up and running in about 10 minutes with no DMS integration, so techs can start today.'),
 ('Can we try TenthGear next to Pencilwrench?', 'Yes. AI Story Writer runs on the tech’s phone or laptop and needs no DMS integration to start, so a store can run both on the same repair orders and compare the stories side by side.'),
 ('Who owns Pencilwrench?', 'StoneEagle acquired Pencilwrench in June 2023. Pencilwrench was created in 2013 by Joe McCue, a former technician turned general manager.'),
]

SOURCES = ['Pencilwrench homepage', 'Pencilwrench Digital Writing Assistant', 'Pencilwrench at NADA 2025 (browser extension)', 'StoneEagle: Pencilwrench product page', 'StoneEagle: West Herr case study', 'StoneEagle: Flex Story announcement (NADA 2026)', 'StoneEagle: acquisition of Pencilwrench (June 2023)']

def feat_card(f, flip):
    key, h, p, vs, alt = f
    shot = f'<div style="display:flex;justify-content:center;background:{SURF};border-radius:12px;padding:20px;order:{2 if flip else 0}"><img src="{IMG[key]}" alt="{alt}" style="width:100%;max-width:360px;height:auto;border-radius:10px;box-shadow:0 12px 30px -14px rgba(15,33,55,.35)"></div>'
    copy = f'<div><h3 style="font-size:22px;font-weight:700">{h}</h3><p style="color:{TEXT2};margin-top:10px">{p}</p><p style="font-size:14px;color:{TEXT2};border-left:3px solid {LINE};padding-left:12px;margin-top:16px">{vs}</p></div>'
    return f'<div style="display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:40px;align-items:center;background:#fff;border:1px solid {LINE};border-radius:14px;padding:32px">{shot}{copy}</div>\n'

def main():
    w, h = 1280, 9400
    s = head('TenthGear vs Pencilwrench', w, h) + '<div style="overflow-x:clip">\n' + nav() + hero()
    s += f'''<section style="padding:88px 0">
  <div style="max-width:780px;margin:0 auto;padding:0 32px">
    <h2 style="font-size:24px;font-weight:800">The short answer</h2>
    <p style="font-size:18px;margin-top:14px">TenthGear and Pencilwrench both help dealership technicians write warranty repair stories: complaint, cause and correction. <b>Pencilwrench</b> is a point-and-click tool built on a library of over 46,000 repair phrases, owned by StoneEagle since 2023. <b>TenthGear</b> is voice-first: the tech talks, a guided chat asks for what a warranty auditor looks for, catches notes that contradict each other, suggests matching service bulletins, and writes the story on a phone or a laptop.</p>
    <div style="display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:14px;margin-top:28px">
      <div style="border:1px solid {TEAL};box-shadow:0 0 0 1px {TEAL} inset;border-radius:12px;padding:20px"><h3 style="font-size:18px;font-weight:700">Choose TenthGear if</h3><p style="color:{TEXT2};margin-top:6px">you want techs talking instead of clicking, and want problems caught before the claim is filed, not after the audit.</p></div>
      <div style="border:1px solid {LINE};border-radius:12px;padding:20px"><h3 style="font-size:18px;font-weight:700">Choose Pencilwrench if</h3><p style="color:{TEXT2};margin-top:6px">you run heavy-duty truck stores, or you want every story assembled from a fixed phrase list.</p></div>
    </div>
  </div>
</section>
<section id="compare" style="padding:88px 0;background:{SURF}">
  <div style="{WRAP}">
    <p style="{KICK}">Side by side</p>
    <h2 style="{H2}">TenthGear vs Pencilwrench, feature by feature</h2>
    <p style="{LEDE};margin-bottom:32px">Pencilwrench facts come from its own public pages and StoneEagle's announcements, linked at the bottom of this page.</p>
{table()}  </div>
</section>
<section style="padding:88px 0">
  <div style="{WRAP}">
    <p style="{KICK}">Credit where it's due</p>
    <h2 style="{H2}">Where Pencilwrench is strong</h2>
    <p style="{LEDE};margin-bottom:32px">Pencilwrench has been in dealership service departments for over a decade. Here is what it does well.</p>
    <div style="display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:16px">
'''
    for t, p in STRENGTHS:
        s += f'      <div style="border:1px solid {LINE};border-radius:12px;padding:22px"><h3 style="font-size:18px;font-weight:700">{t}</h3><p style="color:{TEXT2};margin-top:8px;font-size:15px">{p}</p></div>\n'
    s += f'''    </div>
  </div>
</section>
<section style="padding:88px 0;background:{SURF}">
  <div style="{WRAP}">
    <p style="{KICK}">Where TenthGear pulls ahead</p>
    <h2 style="{H2}">It catches the problems an auditor would</h2>
    <p style="{LEDE};margin-bottom:32px">Real screens from TenthGear. Guide me, the guided chat, works on every repair order, warranty and customer pay.</p>
    <div style="display:flex;flex-direction:column;gap:28px">
'''
    for i, f in enumerate(FEATS):
        s += feat_card(f, i % 2 == 1)
    s += f'''    </div>
  </div>
</section>
<section style="padding:88px 0">
  <div style="{WRAP}">
    <p style="{KICK}">More than the story</p>
    <h2 style="{H2}">One app for the whole repair order</h2>
    <p style="{LEDE};margin-bottom:32px">Pencilwrench writes repair stories. TenthGear also runs the multi point inspection by voice, guides the inspection video, and sends the customer a report with your dealership's name on it. Buy one module or all of them.</p>
    <div style="display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:14px">
      <a href="#top" style="display:block;border:1px solid {LINE};border-radius:12px;padding:20px"><b style="display:block;color:{TEAL}">Voice MPI</b><span style="display:block;color:{TEXT2};font-size:15px;margin-top:4px">The multi point inspection that builds itself</span></a>
      <a href="#top" style="display:block;border:1px solid {LINE};border-radius:12px;padding:20px"><b style="display:block;color:{TEAL}">The product</b><span style="display:block;color:{TEXT2};font-size:15px;margin-top:4px">Voice MPI, inspection video and AI Story Writer</span></a>
      <a href="#top" style="display:block;border:1px solid {LINE};border-radius:12px;padding:20px"><b style="display:block;color:{TEAL}">Free Warranty Story Checker</b><span style="display:block;color:{TEXT2};font-size:15px;margin-top:4px">Paste a story, see it graded the way an auditor reads it</span></a>
    </div>
  </div>
</section>
<section style="padding:88px 0;background:{SURF}">
  <div style="max-width:780px;margin:0 auto;padding:0 32px">
    <h2 style="{H2};text-align:center">TenthGear vs Pencilwrench: questions</h2>
    <div style="margin-top:28px">
'''
    for q, a in FAQS:
        s += f'      <details open="" style="border-bottom:1px solid {LINE};padding:18px 0"><summary style="font-weight:700;font-size:17px">{q}</summary><p style="color:{TEXT2};margin-top:10px">{a}</p></details>\n'
    s += f'''    </div>
  </div>
</section>
<section style="padding:88px 0;background:{NAVY};color:#fff">
  <div style="max-width:780px;margin:0 auto;padding:0 32px;text-align:center">
    <h2 style="{H2}">See it on your own repair orders</h2>
    <p style="font-size:18px;color:{MUTED};margin-top:14px">Bring a story your techs wrote in Pencilwrench. We'll run the same job through TenthGear on the call.</p>
    <div style="margin-top:28px"><a href="#top" style="{BTN}">Book a Demo</a></div>
  </div>
</section>
<section style="padding:40px 0 56px;font-size:14px;color:{TEXT2}">
  <div style="max-width:780px;margin:0 auto;padding:0 32px">
    <h2 style="font-size:18px;color:{TEXT};font-weight:800">Sources</h2>
    <p style="margin-top:8px">Every Pencilwrench fact on this page comes from these pages, checked December 7, 2026. Pencilwrench is a trademark of its owner. TenthGear is not affiliated with Pencilwrench or StoneEagle.</p>
    <ul style="margin:10px 0 0;padding-left:18px">
''' + ''.join(f'      <li style="margin-top:4px;text-decoration:underline">{x_}</li>\n' for x_ in SOURCES) + '''    </ul>
  </div>
</section>
</div>
''' + tail(w, h)
    return s, w, h

def section_open(kicker, h2, lede):
    return f'''<div style="overflow-x:clip">
<section style="padding:72px 0 88px;background:{SURF}">
  <div style="{WRAP}">
    <p style="{KICK}">{kicker}</p>
    <h2 style="{H2}">{h2}</h2>
    <p style="{LEDE};margin-bottom:40px">{lede}</p>
'''

def li(t, color):
    return f'<li style="display:flex;gap:8px;align-items:flex-start;margin-top:8px"><span style="flex:none;width:8px;height:8px;border-radius:50%;background:{color};margin-top:8px"></span><span>{t}</span></li>'

def layout_a():
    w, h = 1280, 1180
    pw_only = ['Heavy-duty truck coverage', 'On the market since 2013', 'A published OEM audit case study (West Herr)', 'A tool for the scheduling and BDC team', 'Every sentence from a fixed phrase library']
    both = ['Writes warranty 3C stories', 'Flags required warranty documentation', 'Asks for what is missing', 'Voice input', 'Works in a laptop browser']
    tg_only = ['Writes like a person, not stitched phrases', 'Grades every story A to F', 'Catches notes that contradict each other', 'Flags a cause that reads as wear or damage', 'Suggests matching service bulletins, any make', 'Reads a photo of a printout or bulletin', 'Reminds parts to bill one-time-use hardware', 'iPhone and Android apps', 'Voice MPI, video and customer report']
    s = head('Layout A: Venn', w, h) + section_open('Side by side', 'What each one does, and where they overlap', 'Pencilwrench facts come from its own public pages and StoneEagle’s announcements, linked at the bottom of this page.')
    s += f'''    <div style="position:relative;height:700px;margin:0 -80px">
      <div style="position:absolute;left:0;top:0;width:740px;height:660px;border-radius:50%;background:rgba(155,151,153,.16);border:2px solid #9b9799"></div>
      <div style="position:absolute;left:476px;top:0;width:740px;height:660px;border-radius:50%;background:rgba(42,157,143,.12);border:2px solid {TEAL}"></div>
      <p style="position:absolute;left:100px;top:70px;font-size:24px;font-weight:800">Pencilwrench only</p>
      <p style="position:absolute;left:500px;top:70px;font-size:20px;font-weight:800;width:216px;text-align:center">Both</p>
      <p style="position:absolute;left:840px;top:70px;font-size:24px;font-weight:800;color:{TEAL}">TenthGear only</p>
      <ul style="position:absolute;left:80px;top:140px;width:290px;margin:0;padding:0;list-style:none;font-size:16px;line-height:1.4">{''.join(li(t, '#9b9799') for t in pw_only)}</ul>
      <ul style="position:absolute;left:504px;top:150px;width:210px;margin:0;padding:0;list-style:none;font-size:15px;line-height:1.4">{''.join(li(t, NAVY) for t in both)}</ul>
      <ul style="position:absolute;left:780px;top:130px;width:310px;margin:0;padding:0;list-style:none;font-size:15px;line-height:1.35">{''.join(li(t, TEAL) for t in tg_only)}</ul>
    </div>
    <p style="font-size:13px;color:{TEXT2};max-width:90ch">"TenthGear only" means not listed on pencilwrench.com, its Digital Writing Assistant page, StoneEagle's Pencilwrench page, or the January 2026 Flex Story announcement, checked December 7, 2026. If Pencilwrench offers it, email hello@tenthgear.ai and we will correct this page.</p>
  </div>
</section>
</div>
''' + tail(w, h)
    return s, w, h

def bar(n, total, color):
    pct = round(100 * n / total)
    return f'<div style="height:14px;border-radius:7px;background:#e9edf2;overflow:hidden"><div style="height:100%;width:{pct}%;background:{color};border-radius:7px"></div></div>'

def layout_b():
    w, h = 1280, 1500
    rows = [
      ('Writing the story', 4, 1, 4, 'Reads like a person wrote it, separate writing for auditors and customers, every story graded A to F. Both take voice input.'),
      ('Catching problems before the claim', 5, 2, 5, 'Both flag required documentation and ask for what is missing. Only TenthGear catches contradicting notes, flags wear or damage causes, and leaves open gaps on the line.'),
      ('Bulletins, printouts and parts', 4, 0, 4, 'Bulletin suggestions for any make, bulletin steps into the notes, printout photos, one-time-use hardware reminders.'),
      ('Where it runs', 3, 2, 3, 'Both work in a laptop browser and alongside your DMS. Only TenthGear has iPhone and Android apps.'),
      ('Beyond the repair story', 2, 0, 2, 'Voice MPI, inspection video, customer report and manager dashboards.'),
      ('Where Pencilwrench is ahead', 0, 4, 4, 'Since 2013, heavy-duty trucks, the West Herr audit case study, and a tool for the scheduling desk.'),
    ]
    tg_t = sum(r[1] for r in rows); pw_t = sum(r[2] for r in rows); tot = sum(r[3] for r in rows)
    s = head('Layout B: Scorecard', w, h) + section_open('Side by side', 'The scorecard', 'Every row of the full comparison, counted. Pencilwrench facts come from its own public pages and StoneEagle’s announcements.')
    s += f'''    <div style="display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:16px;margin-bottom:40px">
      <div style="background:#fff;border:2px solid {TEAL};border-radius:14px;padding:28px"><p style="font-size:15px;font-weight:700;color:{TEAL}">TenthGear</p><p style="font-size:64px;font-weight:800;line-height:1.1;margin-top:6px">{tg_t} <span style="font-size:24px;color:{TEXT2};font-weight:600">of {tot}</span></p></div>
      <div style="background:#fff;border:1px solid {LINE};border-radius:14px;padding:28px"><p style="font-size:15px;font-weight:700">Pencilwrench</p><p style="font-size:64px;font-weight:800;line-height:1.1;margin-top:6px">{pw_t} <span style="font-size:24px;color:{TEXT2};font-weight:600">of {tot}</span></p></div>
    </div>
    <div style="background:#fff;border:1px solid {LINE};border-radius:14px;padding:8px 28px">
'''
    for i, (t, a, b, n_, d) in enumerate(rows):
        border = '' if i == 0 else f'border-top:1px solid {LINE};'
        s += f'''      <div style="{border}display:grid;grid-template-columns:minmax(0,1.1fr) minmax(0,1fr);gap:32px;padding:22px 0;align-items:center">
        <div><h3 style="font-size:18px;font-weight:700">{t}</h3><p style="font-size:14px;color:{TEXT2};margin-top:6px">{d}</p></div>
        <div style="display:flex;flex-direction:column;gap:10px">
          <div style="display:grid;grid-template-columns:110px minmax(0,1fr) 56px;gap:12px;align-items:center;font-size:14px"><span style="font-weight:700;color:{TEAL}">TenthGear</span>{bar(a, n_, TEAL)}<span style="font-weight:700;text-align:right">{a} of {n_}</span></div>
          <div style="display:grid;grid-template-columns:110px minmax(0,1fr) 56px;gap:12px;align-items:center;font-size:14px"><span style="font-weight:700">Pencilwrench</span>{bar(b, n_, '#6b6769')}<span style="font-weight:700;text-align:right">{b} of {n_}</span></div>
        </div>
      </div>
'''
    s += f'''    </div>
    <p style="font-size:13px;color:{TEXT2};margin-top:14px;max-width:90ch">Counts follow the full feature table below. A Pencilwrench feature counts as missing when it is not listed on pencilwrench.com, its Digital Writing Assistant page, StoneEagle's Pencilwrench page, or the January 2026 Flex Story announcement, checked December 7, 2026. If Pencilwrench offers it, email hello@tenthgear.ai and we will correct this page.</p>
  </div>
</section>
</div>
''' + tail(w, h)
    return s, w, h

def layout_c():
    w, h = 1280, 1900
    pw_steps = [
      ('Start the story', 'Flex Story starts at the system level, then the tech works down to the component.'),
      ('Point and click', 'The tech builds each line from a library of over 46,000 repair phrases.'),
      ('Fill the red flags', 'Red warning indicators show the documentation the OEM requires.'),
      ('Into the DMS', 'A browser extension works alongside web-based DMSs.'),
    ]
    tg_steps = [
      ('Talk', 'The tech leaves voice notes between jobs, in their own words.', 'voice'),
      ('Answer what is missing', 'Guide me reads the notes and asks only about the gaps. Two notes disagree? It asks which is right.', 'contra'),
      ('Confirm the bulletin', 'TenthGear checks the manufacturer’s bulletins for that vehicle and asks if one applies.', 'bulletin'),
      ('Bill the hardware', 'The axle nut can’t be reused. One tap tells the parts counter.', 'parts'),
      ('Graded before it goes in', 'TenthGear writes the story and grades it A to F on the six things an auditor checks.', 'grade'),
    ]
    s = head('Layout C: One job, two ways', w, h) + section_open('Side by side', 'One job, two ways', 'A left front CV axle, clicking on hard turns, written up in each tool. Pencilwrench steps come from its own pages and StoneEagle’s announcements.')
    s += f'    <div style="display:grid;grid-template-columns:minmax(0,.8fr) minmax(0,1.2fr);gap:28px;align-items:start">\n'
    s += f'      <div style="background:#fff;border:1px solid {LINE};border-radius:14px;padding:28px"><p style="font-size:20px;font-weight:800">Pencilwrench</p><p style="font-size:14px;color:{TEXT2};margin-top:4px">Point and click</p><ol style="margin:20px 0 0;padding:0;list-style:none">\n'
    for i, (t, d) in enumerate(pw_steps, 1):
        s += f'        <li style="display:flex;gap:14px;padding:16px 0;border-top:1px solid {LINE}"><span style="flex:none;width:32px;height:32px;border-radius:50%;background:#e9edf2;font-weight:800;display:flex;align-items:center;justify-content:center">{i}</span><div><p style="font-weight:700">{t}</p><p style="font-size:14px;color:{TEXT2};margin-top:4px">{d}</p></div></li>\n'
    s += f'        <li style="padding:16px 0 0;border-top:1px solid {LINE}"><p style="font-weight:700">The result</p><p style="font-size:14px;color:{TEXT2};margin-top:4px">A story assembled from stock phrases. Contradicting notes, bulletins and one-time-use parts are left to the tech to catch.</p></li>\n      </ol></div>\n'
    s += f'      <div style="background:#fff;border:2px solid {TEAL};border-radius:14px;padding:28px"><p style="font-size:20px;font-weight:800;color:{TEAL}">TenthGear</p><p style="font-size:14px;color:{TEXT2};margin-top:4px">Talk, then answer what is missing</p><ol style="margin:20px 0 0;padding:0;list-style:none">\n'
    for i, (t, d, k) in enumerate(tg_steps, 1):
        s += f'        <li style="display:grid;grid-template-columns:32px minmax(0,1fr) 260px;gap:14px;padding:18px 0;border-top:1px solid {LINE};align-items:start"><span style="width:32px;height:32px;border-radius:50%;background:{TEAL};color:#fff;font-weight:800;display:flex;align-items:center;justify-content:center">{i}</span><div><p style="font-weight:700">{t}</p><p style="font-size:14px;color:{TEXT2};margin-top:4px">{d}</p></div><img src="{IMG[k]}" alt="{t}" style="width:100%;height:auto;border-radius:8px;border:1px solid {LINE}"></li>\n'
    s += f'        <li style="padding:16px 0 0;border-top:1px solid {LINE}"><p style="font-weight:700">The result</p><p style="font-size:14px;color:{TEXT2};margin-top:4px">A story in plain language, graded, with the contradiction settled, the bulletin named and the hardware billed.</p></li>\n      </ol></div>\n    </div>\n'
    s += f'''    <p style="font-size:13px;color:{TEXT2};margin-top:14px;max-width:90ch">Pencilwrench's public pages and its January 2026 Flex Story announcement do not list contradiction checks, bulletin suggestions or one-time-use hardware reminders (checked December 7, 2026). If Pencilwrench offers them, email hello@tenthgear.ai and we will correct this page.</p>
  </div>
</section>
</div>
''' + tail(w, h)
    return s, w, h

files = {'Main.dc.html': main(), 'LayoutA-Venn.dc.html': layout_a(), 'LayoutB-Scorecard.dc.html': layout_b(), 'LayoutC-OneJob.dc.html': layout_c()}
for name, (src, w, h) in files.items():
    open(os.path.join(P, name), 'w').write(src)
    print(name, len(src))

mw, mh = files['Main.dc.html'][1:]
X2 = mw + 120
ya, yb = 0, files['LayoutA-Venn.dc.html'][2] + 220
yc = yb + files['LayoutB-Scorecard.dc.html'][2] + 220
canvas = {
 "v": 3, "createdOnFiles": {"v": 1, "at": datetime.datetime.now(datetime.UTC).strftime('%Y-%m-%dT%H:%M:%SZ')},
 "title": "TenthGear vs Pencilwrench page", "launch": {"view": "canvas"}, "pages": [],
 "boards": {
  "Main.dc.html": {"x": 0, "y": 0, "w": mw, "h": mh, "expand": "fill", "title": "Page v2: retype any copy in place"},
  "LayoutA-Venn.dc.html": {"x": X2, "y": ya, "w": 1280, "h": files['LayoutA-Venn.dc.html'][2], "title": "A: Venn (what each does, where they overlap)"},
  "LayoutB-Scorecard.dc.html": {"x": X2, "y": yb, "w": 1280, "h": files['LayoutB-Scorecard.dc.html'][2], "title": "B: Scorecard (rows counted, bars per group)"},
  "LayoutC-OneJob.dc.html": {"x": X2, "y": yc, "w": 1280, "h": files['LayoutC-OneJob.dc.html'][2], "title": "C: One job, two ways (same CV axle, step by step)"},
 },
 "order": ["Main.dc.html", "LayoutA-Venn.dc.html", "LayoutB-Scorecard.dc.html", "LayoutC-OneJob.dc.html"],
 "notes": {
  "t1": {"x": X2, "y": -300, "text": "Alternate ways to show the difference", "kind": "title1", "maxW": 1280},
  "n1": {"x": X2 + 1360, "y": 0, "w": 380, "fill": "blue", "text": "Pick one by letter.\nA, B or C goes right above the feature table (the table stays for search engines and AI answers).\nOr say \"A instead of the table\" to replace it.\nNo pick = the page keeps the table only."},
  "n2": {"x": X2 + 1360, "y": yb, "w": 380, "fill": "blue", "text": "B counts the table's rows: 18 of 22 vs 9 of 22. \"How the story gets written\" has no check either way, so it is not counted. The Pencilwrench-ahead row shows them winning 4 of 4, on purpose."},
  "n3": {"x": X2 + 1360, "y": yc, "w": 380, "fill": "orange", "text": "C's Pencilwrench steps are drawn from their own pages (system-level start, phrase library, red indicators, browser extension). We have not watched a tech use it. Fine as is, or soften the step names."},
  "n4": {"x": -440, "y": 0, "w": 380, "fill": "blue", "text": "This is the page as built (round 2): Pencilwrench spelling throughout, Guide me on every repair order, and the new story grade card.\nRetype any words in place. The live page gets your copy verbatim."},
  "n5": {"x": -440, "y": mh - 900, "w": 380, "fill": "orange", "text": "Closing offer: \"Bring a story your techs wrote in Pencilwrench. We'll run the same job through TenthGear on the call.\" It is a promise for your demos. Keep, reword or delete."},
 },
 "designSystems": [],
}
open(os.path.join(P, 'canvas.json'), 'w').write(json.dumps(canvas, indent=1))
print('canvas ok', X2, yb, yc)
