import re, json, sys
F='/private/tmp/claude-501/s/780293948828/scratchpad/claude-0/a/00000000-0000-0000-0000-000000000000/scratchpad/artifact-files/43394f05-a1d3-4a81-9708-5beeef4d68e4/project/'
OUT='/private/tmp/claude-501/s/780293948828/scratchpad/vsboard4/project/'
main=open(F+'Main.dc.html').read(); m2=open(F+'Main-2.dc.html').read()
venn=open(F+'LayoutA-Venn.dc.html').read(); score=open(F+'LayoutB-Scorecard.dc.html').read()
tr=open(F+'ShortAnswer-Treatments.dc.html').read()
def body(doc):  # inner of <div style="overflow-x:clip"> ... </div>\n</x-dc>
    a=doc.index('<div style="overflow-x:clip">')+len('<div style="overflow-x:clip">'); b=doc.index('</div>\n</x-dc>'); return doc[a:b]
head=main[:main.index('<div style="overflow-x:clip">')]
tail=main[main.index('</div>\n</x-dc>')+len('</div>\n'):]
mb=body(main); m2b=body(m2)
# --- S2 short answer: take S2 frame inner from the treatments sheet
i=tr.index('>S2<'); j=tr.index('>S3<')
s2chunk=tr[i:j]
k=s2chunk.index('<div style="max-width:880px;margin:0 auto;padding:0 32px">')+len('<div style="max-width:880px;margin:0 auto;padding:0 32px">')
inner=s2chunk[k:]
inner=inner[:inner.rindex('</div></div>')]  # strip frame closers
short_new='<section style="padding:88px 0">\n  <div style="max-width:880px;margin:0 auto;padding:0 32px">\n'+inner+'\n  </div>\n</section>\n'
a=mb.index('<section style="padding:88px 0">\n  <div style="max-width:780px'); b=mb.index('<section id="compare"')
mb=mb[:a]+short_new+mb[b:]
# --- numbered strip, at the top of "Where TenthGear pulls ahead"
steps=['The tech shares voice notes','AI writer creates a draft story','Finds relevant bulletins','Settles contradictions and fills gaps','Grades the final story']
strip=''.join(f'<li style="background:#fff;border:1px solid #e3e7ec;border-radius:12px;padding:16px"><span style="display:flex;width:28px;height:28px;border-radius:50%;background:#2A9D8F;color:#fff;font-weight:800;font-size:14px;align-items:center;justify-content:center">{n}</span><p style="font-size:15px;font-weight:600;margin-top:10px;line-height:1.35">{t}</p></li>' for n,t in enumerate(steps,1))
lede='<p style="font-size:18px;color:#5b6470;max-width:62ch;margin-top:14px;margin-bottom:32px">Real screens from TenthGear. Guide me, the guided chat, works on every repair order, warranty and customer pay.</p>'
assert lede in mb
stripblock=('<div style="margin-top:28px;background:#fff;border:1px solid #e3e7ec;border-radius:14px;padding:24px"><p style="font-size:17px">On every repair order, before the claim goes in:</p>'
 f'<ol style="list-style:none;margin:16px 0 0;padding:0;display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:10px">{strip}</ol></div>'
 '<p style="font-size:18px;color:#5b6470;max-width:62ch;margin-top:40px;margin-bottom:32px">Real screens from TenthGear, step by step. Guide me, the guided chat, works on every repair order, warranty and customer pay.</p>')
mb=mb.replace(lede,stripblock)
# --- sections from layouts
vsec=body(venn).strip()+'\n'; ssec=body(score).strip()+'\n'
vsec=vsec.replace('Side by side</p>','At a glance</p>',1)
ssec=ssec.replace('padding:72px 0 88px;background:#F7F9FC','padding:88px 0;background:#fff',1).replace('Side by side</p>','The count</p>',1)
vsec=vsec.replace('padding:72px 0 88px','padding:88px 0',1)
cmp_='<section id="compare" style="padding:88px 0;background:#F7F9FC">'
split='<section style="padding:88px 0;background:#F7F9FC">\n  <div style="max-width:1120px;margin:0 auto;padding:0 32px">\n    <p style="font-size:13px;font-weight:700;color:#2A9D8F;letter-spacing:.02em;margin-bottom:12px">Where TenthGear pulls ahead</p>'
assert cmp_ in mb and split in mb
def page(extra, table_bg):
    s=mb.replace(cmp_, extra+cmp_.replace('#F7F9FC',table_bg))
    p=s.index(split); return s[:p], s[p:]+m2b
def doc(inner,title,h):
    return head.replace('<title>TenthGear vs Pencilwrench</title>',f'<title>{title}</title>')+'<div style="overflow-x:clip">'+inner+'</div>\n'+re.sub(r'"height":\d+',f'"height":{h}',tail)
H=json.loads(sys.argv[1]) if len(sys.argv)>1 else {}
pa1,pa2=page(vsec,'#fff')
pb1,pb2=page(vsec+ssec,'#F7F9FC')
files={'PageA-1.dc.html':(pa1,'Page with A, part 1'),'PageA-2.dc.html':(pa2,'Page with A, part 2'),'PageAB-1.dc.html':(pb1,'Page with A and B, part 1'),'PageAB-2.dc.html':(pb2,'Page with A and B, part 2')}
for f,(inner,t) in files.items():
    open(OUT+f,'w').write(doc(inner,t,H.get(f,4000)))
print('ok')
