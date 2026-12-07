import json,re,sys
OUT='/private/tmp/claude-501/s/780293948828/scratchpad/vsboard5/project/'
TEAL,NAVY,TEXT,T2,LINE,SURF,GREY='#2A9D8F','#0F2137','#1b2430','#5b6470','#e3e7ec','#F7F9FC','#6b6869'
# (label, tg_note, pw_note, tg_has, pw_has, tg_level, pw_level)   level 0-3
G=[
('Writing the story',[
 ('Reads like a person wrote it, not stitched from stock phrases','', 'Built from "over 46,000 repair phrases"',1,0,3,1),
 ('Voice input','Voice notes feed a guided chat','Voice-to-text, announced January 2026',1,1,3,2),
 ('Separate writing for warranty auditors and for customers','','',1,0,3,0),
 ('Every story graded A to F before it is sent','6 criteria on warranty stories','',1,0,3,0)]),
('Catching problems before the claim',[
 ('Flags required warranty documentation','Grades the story on 6 warranty criteria and names what is missing','Red warning indicators',1,1,3,3),
 ('Asks for what is missing','One question at a time, built from the tech’s own notes','A guided checklist',1,1,3,2),
 ('Catches notes that contradict each other','','',1,0,3,0),
 ('Flags a cause that reads as wear or outside damage','','',1,0,3,0),
 ('Leaves open gaps on the line for the advisor and warranty admin','','',1,0,3,0)]),
('Bulletins, printouts and parts',[
 ('Suggests service bulletins that match the job, any make','','',1,0,3,0),
 ('Adds the bulletin’s steps to the tech’s notes','','',1,0,3,0),
 ('Reads a photo of a test printout or a bulletin','','',1,0,3,0),
 ('Reminds the parts counter to bill one-time-use hardware','','',1,0,3,0)]),
('Where it runs',[
 ('iPhone and Android apps','','',1,0,3,0),
 ('Laptop browser','The full app in any browser, nothing to install','Browser extension for web-based DMSs',1,1,3,3),
 ('DMS connection','10 DMS platforms','Works alongside your DMS',1,1,3,2)]),
('Beyond the repair story',[
 ('Voice MPI, inspection video and customer report','','',1,0,3,0),
 ('Manager dashboards for each tech’s stories','','',1,0,3,0)]),
('Where Pencilwrench is ahead',[
 ('Years on the market','Newer','Since 2013',0,1,1,3),
 ('Heavy-duty truck coverage (DTNA, Kenworth, Peterbilt, Freightliner, Mitsubishi Fuso)','Not our focus','',0,1,0,3),
 ('Published OEM warranty audit case study','Not yet','West Herr, 150 ROs',0,1,0,3),
 ('Tool for the scheduling and BDC team','','Complaints by Pencilwrench',0,1,0,3)]),
]
def yes(c): return f'<svg width="22" height="22" viewBox="0 0 24 24" aria-label="Yes"><circle cx="12" cy="12" r="11" fill="{c}"/><path d="M7 12.5l3.2 3.2L17 9" stroke="#fff" stroke-width="2.4" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg>'
def no(): return f'<svg width="22" height="22" viewBox="0 0 24 24" aria-label="Not listed"><circle cx="12" cy="12" r="10.5" fill="none" stroke="#c9ced5" stroke-width="1.5"/><path d="M8 12h8" stroke="#aab1ba" stroke-width="2" stroke-linecap="round"/></svg>'
KICK=f'<p style="font-size:13px;font-weight:700;color:{TEAL};letter-spacing:.02em;margin-bottom:12px">Side by side</p><h2 style="font-size:36px;line-height:1.15;font-weight:800">TenthGear vs Pencilwrench, feature by feature</h2>'
FOOT=f'<p style="font-size:13px;color:{T2};margin-top:16px;max-width:90ch">{{extra}}Pencilwrench facts come from its own public pages and StoneEagle’s announcements, linked at the bottom of this page. A dash means not listed there, checked December 7, 2026. If Pencilwrench offers it, email hello@tenthgear.ai and we will correct this page.</p>'
def label(code,cap): return f'<div style="display:flex;align-items:baseline;gap:14px;margin:0 0 20px"><span style="font-size:28px;font-weight:800;color:{TEAL}">{code}</span><span style="font-size:15px;color:{T2}">{cap}</span></div>'

# ---------- T1: clean checklist
def t1():
    h=''
    for g,rows in G:
        tg=sum(r[3] for r in rows); pw=sum(r[4] for r in rows); n=len(rows)
        items=''
        for i,(lab,tn,pn,th,ph,_,__) in enumerate(rows):
            sub=' · '.join(x for x in [f'<span style="color:{TEAL}">TenthGear:</span> {tn}' if tn else '', f'Pencilwrench: {pn}' if pn else ''] if x)
            bt='' if i==0 else f'border-top:1px solid {LINE};'
            items+=(f'<div style="{bt}display:grid;grid-template-columns:minmax(0,1fr) 120px 120px;align-items:center;padding:16px 0">'
                    f'<div><p style="font-size:17px;font-weight:600;line-height:1.35">{lab}</p>'+(f'<p style="font-size:14px;color:{T2};margin-top:4px">{sub}</p>' if sub else '')+'</div>'
                    f'<div style="display:flex;justify-content:center">{yes(TEAL) if th else no()}</div><div style="display:flex;justify-content:center">{yes(GREY) if ph else no()}</div></div>')
        h+=(f'<div style="background:#fff;border:1px solid {LINE};border-radius:14px;padding:8px 28px 8px;margin-top:20px">'
            f'<div style="display:grid;grid-template-columns:minmax(0,1fr) 120px 120px;align-items:end;padding:18px 0 10px;border-bottom:2px solid {TEXT}">'
            f'<h3 style="font-size:20px;font-weight:800">{g}</h3><p style="text-align:center;font-size:13px;font-weight:800;color:{TEAL}">TenthGear<br><span style="font-size:15px">{tg} of {n}</span></p><p style="text-align:center;font-size:13px;font-weight:800;color:{GREY}">Pencilwrench<br><span style="font-size:15px">{pw} of {n}</span></p></div>'
            f'{items}</div>')
    return h+FOOT.replace('{extra}','')

# ---------- T2: magnitude
def segs(n,c):
    return '<span style="display:inline-flex;gap:4px">'+''.join(f'<span style="width:34px;height:10px;border-radius:3px;background:{c if k<n else "#e6e9ee"}"></span>' for k in range(3))+'</span>'
WORD={0:'Not listed',1:'Basic',2:'Partial',3:'Full'}
def t2():
    leg=(f'<div style="display:flex;gap:28px;align-items:center;font-size:14px;color:{T2};margin:20px 0 8px">'
         +''.join(f'<span style="display:inline-flex;gap:10px;align-items:center">{segs(k,TEXT)} {WORD[k]}</span>' for k in (3,2,1,0))+'</div>')
    h=leg
    for g,rows in G:
        tgs=sum(r[5] for r in rows); pws=sum(r[6] for r in rows); mx=3*len(rows)
        items=''
        for i,(lab,tn,pn,_,__,tl,pl) in enumerate(rows):
            bt='' if i==0 else f'border-top:1px solid {LINE};'
            items+=(f'<div style="{bt}display:grid;grid-template-columns:minmax(0,1fr) 300px 300px;gap:24px;align-items:center;padding:14px 0">'
                    f'<p style="font-size:16px;font-weight:600;line-height:1.35">{lab}</p>'
                    f'<div style="display:flex;align-items:center;gap:12px">{segs(tl,TEAL)}<span style="font-size:13px;color:{T2}">{tn or WORD[tl]}</span></div>'
                    f'<div style="display:flex;align-items:center;gap:12px">{segs(pl,GREY)}<span style="font-size:13px;color:{T2}">{pn or WORD[pl]}</span></div></div>')
        def tot(v,c): return f'<div style="display:flex;align-items:center;gap:10px"><span style="flex:1;height:8px;border-radius:4px;background:#e6e9ee;position:relative;overflow:hidden"><span style="position:absolute;left:0;top:0;bottom:0;width:{round(100*v/mx)}%;background:{c}"></span></span><span style="font-size:13px;font-weight:800;color:{c};width:52px">{v} / {mx}</span></div>'
        h+=(f'<div style="background:#fff;border:1px solid {LINE};border-radius:14px;padding:8px 28px;margin-top:20px">'
            f'<div style="display:grid;grid-template-columns:minmax(0,1fr) 300px 300px;gap:24px;align-items:center;padding:18px 0 12px;border-bottom:2px solid {TEXT}">'
            f'<h3 style="font-size:20px;font-weight:800">{g}</h3><div><p style="font-size:12px;font-weight:800;color:{TEAL};margin-bottom:6px">TENTHGEAR</p>{tot(tgs,TEAL)}</div><div><p style="font-size:12px;font-weight:800;color:{GREY};margin-bottom:6px">PENCILWRENCH</p>{tot(pws,GREY)}</div></div>'
            f'{items}</div>')
    return h+FOOT.replace('{extra}','Ratings are ours, from each product’s public pages: Full means it does the whole job, Partial a narrower version, Basic the minimum. ')

# ---------- T3: butterfly
def t3():
    h=(f'<div style="display:grid;grid-template-columns:minmax(0,1fr) 380px minmax(0,1fr);gap:0;align-items:end;margin-top:8px;padding:0 0 14px">'
       f'<p style="text-align:right;font-size:22px;font-weight:800;color:{TEAL};padding-right:28px">TenthGear</p><p></p><p style="font-size:22px;font-weight:800;color:{GREY};padding-left:28px">Pencilwrench</p></div>')
    for g,rows in G:
        h+=f'<p style="text-align:center;font-size:12px;font-weight:800;letter-spacing:.08em;text-transform:uppercase;color:{T2};margin:26px 0 10px">{g}</p>'
        for lab,tn,pn,th,ph,_,__ in rows:
            L=(f'<div style="display:flex;justify-content:flex-end;align-items:center;gap:12px;padding:14px 28px;background:{"rgba(42,157,143,.08)" if th else "transparent"};border-radius:12px 0 0 12px">'
               f'<span style="font-size:14px;color:{T2};text-align:right">{tn}</span>{yes(TEAL) if th else no()}</div>')
            R=(f'<div style="display:flex;align-items:center;gap:12px;padding:14px 28px;background:{"rgba(107,104,105,.09)" if ph else "transparent"};border-radius:0 12px 12px 0">'
               f'{yes(GREY) if ph else no()}<span style="font-size:14px;color:{T2}">{pn}</span></div>')
            h+=(f'<div style="display:grid;grid-template-columns:minmax(0,1fr) 380px minmax(0,1fr);align-items:stretch;margin-top:6px">{L}'
                f'<div style="background:#fff;border:1px solid {LINE};display:flex;align-items:center;justify-content:center;text-align:center;padding:12px 18px"><p style="font-size:15px;font-weight:600;line-height:1.35">{lab}</p></div>{R}</div>')
    return h+FOOT.replace('{extra}','')


# ---------- T1b: T1 with notes in hover cards
def tip(icon,name,note,color,open_=False):
    if not note: return f'<span style="display:inline-flex">{icon}</span>'
    return (f'<span class="tip{" open" if open_ else ""}" tabindex="0">{icon}'
            f'<span class="card"><b style="color:{color}">{name}</b><br>{note}</span></span>')
def t1b():
    h=''
    first=True
    for g,rows in G:
        tg=sum(r[3] for r in rows); pw=sum(r[4] for r in rows); n=len(rows)
        items=''
        for i,(lab,tn,pn,th,ph,_,__) in enumerate(rows):
            bt='' if i==0 else f'border-top:1px solid {LINE};'
            op = first and bool(tn) and bool(pn) and th and ph and lab.startswith('Flags required')
            items+=(f'<div style="{bt}display:grid;grid-template-columns:minmax(0,1fr) 120px 120px;align-items:center;padding:16px 0">'
                    f'<p style="font-size:17px;font-weight:600;line-height:1.35">{lab}</p>'
                    f'<div style="display:flex;justify-content:center">{tip(yes(TEAL) if th else no(),"TenthGear",tn,"#5eead4")}</div>'
                    f'<div style="display:flex;justify-content:center">{tip(yes(GREY) if ph else no(),"Pencilwrench",pn,"#cbd5e1",op)}</div></div>')
        h+=(f'<div style="background:#fff;border:1px solid {LINE};border-radius:14px;padding:8px 28px 8px;margin-top:20px">'
            f'<div style="display:grid;grid-template-columns:minmax(0,1fr) 120px 120px;align-items:end;padding:18px 0 10px;border-bottom:2px solid {TEXT}">'
            f'<h3 style="font-size:20px;font-weight:800">{g}</h3><p style="text-align:center;font-size:13px;font-weight:800;color:{TEAL}">TenthGear<br><span style="font-size:15px">{tg} of {n}</span></p><p style="text-align:center;font-size:13px;font-weight:800;color:{GREY}">Pencilwrench<br><span style="font-size:15px">{pw} of {n}</span></p></div>'
            f'{items}</div>')
    return h+FOOT.replace('{extra}','Hover or tap a mark with a ring for the detail. ')
TIPCSS=('.tip{position:relative;display:inline-flex;cursor:pointer;border-radius:50%;outline:none}'
 '.tip::after{content:"";position:absolute;inset:-5px;border-radius:50%;border:1.5px dotted #9aa3ad}'
 '.tip .card{display:none;position:absolute;bottom:calc(100% + 12px);left:50%;transform:translateX(-50%);width:240px;background:#0F2137;color:#fff;font-size:14px;line-height:1.45;padding:12px 14px;border-radius:10px;box-shadow:0 12px 30px -10px rgba(15,33,55,.5);text-align:left;z-index:5}'
 '.tip .card::after{content:"";position:absolute;top:100%;left:50%;margin-left:-7px;border:7px solid transparent;border-top-color:#0F2137}'
 '.tip:hover .card,.tip:focus .card,.tip.open .card{display:block}')

# ---------- T1c: notes shown under each mark
def cellc(icon,note):
    n=f'<p style="font-size:13px;line-height:1.35;color:{T2};margin-top:6px;text-align:center">{note}</p>' if note else ''
    return f'<div style="display:flex;flex-direction:column;align-items:center">{icon}{n}</div>'
def t1c():
    h=''
    cols='minmax(0,1fr) 230px 230px'
    for g,rows in G:
        tg=sum(r[3] for r in rows); pw=sum(r[4] for r in rows); n=len(rows)
        items=''
        for i,(lab,tn,pn,th,ph,_,__) in enumerate(rows):
            bt='' if i==0 else f'border-top:1px solid {LINE};'
            items+=(f'<div style="{bt}display:grid;grid-template-columns:{cols};gap:16px;align-items:start;padding:16px 0">'
                    f'<p style="font-size:17px;font-weight:600;line-height:1.35">{lab}</p>'
                    f'{cellc(yes(TEAL) if th else no(),tn)}{cellc(yes(GREY) if ph else no(),pn)}</div>')
        h+=(f'<div style="background:#fff;border:1px solid {LINE};border-radius:14px;padding:8px 28px 8px;margin-top:20px">'
            f'<div style="display:grid;grid-template-columns:{cols};gap:16px;align-items:end;padding:18px 0 10px;border-bottom:2px solid {TEXT}">'
            f'<h3 style="font-size:20px;font-weight:800">{g}</h3><p style="text-align:center;font-size:13px;font-weight:800;color:{TEAL}">TenthGear<br><span style="font-size:15px">{tg} of {n}</span></p><p style="text-align:center;font-size:13px;font-weight:800;color:{GREY}">Pencilwrench<br><span style="font-size:15px">{pw} of {n}</span></p></div>'
            f'{items}</div>')
    return h+FOOT.replace('{extra}','')

def doc(title,body,H):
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
body{{margin:0;background:{SURF};color:{TEXT};font-family:"DM Sans",system-ui,-apple-system,"Segoe UI",sans-serif;font-size:16px;line-height:1.55}}
h2,h3,p{{margin:0}}h2{{letter-spacing:-.02em}}{TIPCSS}
</style>
</helmet>
<div style="overflow-x:clip">
<section style="padding:72px 0 88px;background:{SURF}">
  <div style="max-width:1120px;margin:0 auto;padding:0 32px">
{body}
  </div>
</section>
</div>
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{{"$preview":{{"width":1280,"height":{H}}}}}'>
class Component extends DCLogic {{
  renderVals() {{ return {{}}; }}
}}
</script>
</body>
</html>
'''
H=json.loads(sys.argv[1]) if len(sys.argv)>1 else {}
for f,t,code,cap,fn in [('Table-T1.dc.html','Table T1','T1','Clean checklist: grouped cards, bigger rows, notes under each label, a count per group.',t1),
                         ('Table-T2.dc.html','Table T2','T2','Magnitude: each feature rated Full, Partial, Basic or not listed, with a total bar per group.',t2),
                         ('Table-T1b.dc.html','Table T1b','T1b','T1 with the notes moved into hover cards: one row per feature. Marks with a dotted ring have a note (one shown open).',t1b),
                         ('Table-T1c.dc.html','Table T1c','T1c','T1 with each product\u2019s note printed under its mark: one line per feature, no hover needed.',t1c),
                         ('Table-T3.dc.html','Table T3','T3','Head to head: feature in the middle, TenthGear on the left, Pencilwrench on the right.',t3)]:
    open(OUT+f,'w').write(doc(t,label(code,cap)+KICK+fn(),H.get(f,3000)))
print('ok')
