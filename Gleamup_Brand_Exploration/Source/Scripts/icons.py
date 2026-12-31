"""Service icons on a 48-unit grid. Vocabulary of the logo only: straight solids, half-discs, squares and a 2-unit slit."""
from gl import *
def hd(cx,cy,r,rot): # half-disc; flat side faces 'rot': 0 right,90 down,180 left,270 up
    p=Path(); n=p.getPen(); n.moveTo((0,-r)); n.curveTo((-r*K,-r),(-r,-r*K),(-r,0)); n.curveTo((-r,r*K),(-r*K,r),(0,r)); n.closePath(); return T(p,cx,cy,1,1,rot)
r=rect
IC={
'desk':('Desks',[r(4,14,40,6),r(4,22,6,20),r(28,22,16,20)]),
'meeting':('Meeting rooms',[hd(23,24,11,0),hd(25,24,11,180),r(19,3,10,7),r(19,38,10,7),r(3,19,7,10),r(38,19,7,10)]),
'reception':('Reception',[hd(24,32,18,90),r(4,34,40,6),r(21,7,6,5)]),
'kitchen':('Kitchens',[hd(20,24,16,270),r(4,14,32,8),r(38,14,6,14)]),
'washroom':('Washrooms',[r(4,18,40,6),hd(24,26,16,270),r(21,6,6,10)]),
'window':('Windows and glass',[r(6,4,17,40),r(25,4,17,19),r(25,25,17,19)]),
'floor':('Floors',[r(4,4,19,19),r(25,25,19,19),r(4,25,19,19)]),
'stairs':('Stairs and halls',[r(4,32,40,12),r(18,18,26,12),r(32,4,12,12)]),
'entrance':('Entrances',[U(hd(23,24,16,0),r(7,24,16,20)) ,U(hd(25,24,16,180),r(25,24,16,20))]),
'waste':('Waste and recycling',[r(6,8,36,6),poly((9,16),(39,16),(35.5,44),(12.5,44))]),
'schedule':('Scheduling',[r(5,5,38,10),r(5,17,11.33,12),r(18.33,17,11.33,12),r(31.66,17,11.34,12),r(5,31,11.33,12),r(18.33,31,11.33,12)]),
'access':('Keys and access',[hd(17,24,13,0),r(19,20,25,8),r(33,30,6,8)]),
}
# entrance: keep only the upper half of each quarter arch above the straight jambs
def q(cx,cy,R_,left):
    p=Path(); n=p.getPen(); s=-1 if left else 1; n.moveTo((cx,cy)); n.lineTo((cx,cy-R_)); n.curveTo((cx+s*R_*K,cy-R_),(cx+s*R_,cy-R_*K),(cx+s*R_,cy)); n.lineTo((cx+s*R_,44)); n.lineTo((cx,44)); n.closePath(); return p
IC['entrance']=('Entrances',[q(23,20,16,True),q(25,20,16,False)])
def svg_inner(k,fill='currentColor'): return ''.join(f'<path fill="{fill}" d="{d(p)}"/>' for p in IC[k][1])
