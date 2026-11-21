# raw.svg (pdftocairo output of the .ai) -> Rive-ready SVG with named part groups.
# Usage: pdftocairo -svg <file.ai> raw.svg && python3 build_rive_svg.py raw.svg out.svg
# NOTE: shape indices / clip ids are specific to kk_kkokki_act_walk_base_v01.ai. Re-run analyze_svg.py on a new file and update the mapping.
import re,sys
src,out=sys.argv[1],sys.argv[2]
s=open(src).read()
def clipd(cid):
    return re.search(r'<clipPath id="%s">\s*<path[^>]*d="([^"]*)"'%cid,s).group(1).strip()
grads={}
def grad(pid,newid):
    m=re.search(r'<linearGradient id="%s"([^>]*)>(.*?)</linearGradient>'%pid,s,re.S)
    stops=re.findall(r'<stop[^>]*/>',m.group(2))
    keep=[stops[0],stops[len(stops)//2],stops[-1]]
    grads[newid]='<linearGradient id="%s"%s>\n%s\n</linearGradient>'%(newid,m.group(1),'\n'.join(keep))
    return 'url(#%s)'%newid
def srcpath(sid):
    m=re.search(r'<g id="%s".*?<path[^>]*d="([^"]*)"'%sid,s,re.S); return m.group(1)
def solid(i):  # i-th plain path (no clip) after defs, by order of appearance in body
    return body_plain[i]
body=s.split('</defs>')[1]
body_plain=re.findall(r'^<path fill-rule="nonzero" fill="(rgb[^"]*)" fill-opacity="1" d="([^"]*)"/>',body,re.M)
# body_plain order: 11 hair,12 eyeL,13 eyeR,14 mouth,15 hair_inner,18 hands,19 center
P=lambda name,d,fill,extra='': '<path id="%s" d="%s" fill="%s"%s/>'%(name,d.strip(),fill,extra)
hair,eyeL,eyeR,mouth,hairin,hands,center=body_plain
parts=[
 ('foot_left',[P('foot_left',clipd('clip-1'),grad('linear-pattern-0','g_foot_left'))]),
 ('foot_right',[P('foot_right',clipd('clip-3'),grad('linear-pattern-1','g_foot_right'))]),
 ('head_body',[P('head_body_base',clipd('clip-5'),grad('linear-pattern-2','g_head_body'))]),
 ('body_detail',[
   P('wing_shadow',clipd('clip-13'),'rgb(92.94%,92.16%,92.16%)',' opacity="0.8"'),
   P('belly_shading',clipd('clip-16'),grad('linear-pattern-4','g_belly'))]),
 ('string',[
   P('string_line',clipd('clip-20'),grad('linear-pattern-6','g_string_line')),
   P('string_bulb',clipd('clip-18'),grad('linear-pattern-5','g_string_bulb'))]),
 ('head',[
   P('blush_left',srcpath('source-5'),'rgb(100%,86.27%,86.27%)',' opacity="0.5" transform="translate(179 393)"'),
   P('blush_right',srcpath('source-8'),'rgb(100%,86.27%,86.27%)',' opacity="0.5" transform="translate(423 393)"'),
   P('comb',clipd('clip-11'),grad('linear-pattern-3','g_comb')),
   P('hair_curl',hair[1],hair[0]),
   P('hair_curl_inner',hairin[1],hairin[0]),
   P('eye_left',eyeL[1],eyeL[0]),
   P('eye_right',eyeR[1],eyeR[0]),
   P('beak',clipd('clip-22'),grad('linear-pattern-7','g_beak')),
   P('mouth_line',mouth[1],mouth[0])]),
 ('clock',[
   P('clock_frame',clipd('clip-24'),grad('linear-pattern-8','g_clock_frame')),
   P('clock_face',clipd('clip-26'),grad('linear-pattern-9','g_clock_face')),
   P('clock_hands',hands[1],hands[0]),
   P('clock_center',center[1],center[0])]),
 ('wing_left',[P('wing_left_shape',clipd('clip-28'),grad('linear-pattern-10','g_wing_left'))]),
 ('wing_right',[P('wing_right_shape',clipd('clip-30'),grad('linear-pattern-11','g_wing_right'))]),
]
w,h=re.search(r'viewBox="([^"]*)"',s).group(1).split()[2:]
o=['<?xml version="1.0" encoding="UTF-8"?>',
   '<svg xmlns="http://www.w3.org/2000/svg" width="%s" height="%s" viewBox="0 0 %s %s">'%(w,h,w,h),
   '<defs>']+list(grads.values())+['</defs>','<g id="mascot">']
for gid,ps in parts:
    o.append('<g id="%s">'%gid); o+=ps; o.append('</g>')
o+=['</g>','</svg>']
open(out,'w').write('\n'.join(o)+'\n')
