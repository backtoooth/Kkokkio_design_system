# Lists every drawn shape in a pdftocairo SVG with clip ids, bbox and fill.
# Usage: python3 analyze_svg.py raw.svg
import re,sys,xml.etree.ElementTree as ET
NS={'s':'http://www.w3.org/2000/svg','x':'http://www.w3.org/1999/xlink'}
S='{http://www.w3.org/2000/svg}'
t=ET.parse(sys.argv[1]);r=t.getroot()
defs=r.find(S+'defs');byid={e.get('id'):e for e in r.iter() if e.get('id')}
def bbox(d):
    n=list(map(float,re.findall(r'-?\d+\.?\d*',d)));xs=n[0::2];ys=n[1::2]
    return (round(min(xs)),round(min(ys)),round(max(xs)),round(max(ys)))
def cid(g):
    m=re.search(r'#([^)]+)',g.get('clip-path') or '');return m.group(1) if m else None
items=[c for c in r if c.tag!=S+'defs']
for i,it in enumerate(items):
    clips=[];e=it
    while e is not None and e.tag==S+'g':
        if cid(e): clips.append(cid(e))
        kids=list(e); e=kids[0] if kids else None
    shape=None
    if clips:
        cp=byid[clips[-1]];p=cp[0]
        shape=p.get('d') if p.tag==S+'path' else None
    leaf=e
    d=shape or (leaf.get('d') if leaf is not None and leaf.tag==S+'path' else None)
    fill=leaf.get('fill') if leaf is not None else None
    if fill and fill.startswith('url'):
        g=byid[fill[5:-1]];st=g.findall(S+'stop');fill='grad '+st[0].get('stop-color')+'->'+st[-1].get('stop-color')
    print(i,leaf.tag.replace(S,'') if leaf is not None else '-',clips,bbox(d) if d else '-',fill,it.get('mask'))
