"""Dimension, mass and static screens, in mm, kg, N and USD. No hardware ratings."""
from details import *
from form import face, stack, levels, blank, skin
from measure import Box,Pos,Rot,Cylinder,solids,envelope
from math import pi, hypot
from itertools import combinations

def crown():
    print('Crown for previous 16 mm skin. Four meridians, mm')
    for label,h in [('rail',1304),('post',stack[1][1]),('sheet',1270),('last screw',1240),('rib',1266)]:
        z=np.linspace(h,1502,501)
        paths=[length(face(1,n,np.full_like(z,.5),(z-600)/902)) for n in range(4)]
        print(label,1502-h,'vertical, over surface',np.round(paths,1))
    g=skin(1,0,105,165)
    print('Last side panel grid height, gap to cap',max(g[g[:,0,2]<=1334,0,2]),1346-max(g[g[:,0,2]<=1334,0,2]))
def fit():
    eyes=[Pos(*(p-a*15.5))*Rot(90+np.degrees(np.arcsin(-a[2])),0,0)*Cylinder(45,31) for p,a in eye_axes()]
    hood=[Pos(91,0,469)*Box(144,208,5),Pos(160,0,459)*Box(5,208,17),Pos(20,0,410)*Box(4,208,114)]
    shoe=[Pos(s*78,-130,90)*Box(32,40,48) for s in [-1,1]]
    pvc=[Pos(s*78,-130,7)*Cylinder(16,82) for s in [-1,1]]
    pvc+=[Pos(s*78,-151,-34)*Rot(90,0,0)*Cylinder(16,42) for s in [-1,1]]
    tip=[Pos(s*78,-187,-34)*Rot(90,0,0)*Cylinder(21,30) for s in (-1,1)]
    pod=Pos(0,-388,875)*Box(130,110,96)
    ribs=[Pos(s*106,-287,865)*Box(9,226,150) for s in (-1,1)]
    lower=[Pos(x,-323,h)*Rot(90,0,0)*Cylinder(10,310) for x in [-88,88] for h in [730,1240]]

    for group,pairs in [
        ('cup/cup',combinations(eyes,2)),
        ('cup to PVC, cuffs and saddle',[(e,b) for e in eyes for b in shoe+pvc+tip]),
        ('pod to outside ribs',[(pod,r) for r in ribs]),
        ('pod to abdomen driver',[(pod,r) for r in lower]),
        ('driver to eye',[(Pos(x,-258,h)*Rot(90,0,0)*Cylinder(10,184),e) for x in [-88,88] for h in [315,445] for e in eyes]),
        ('two bay doors and hood',[(Pos(331,0,330)*Box(382,190,190),b) for b in hood]),
        ('hood and rear sheet',[(Pos(172,0,332.5)*Box(4,212,281),b) for b in hood])]:
        d=min(a.distance_to(b) for a,b in pairs)
        print(group,round(d,2))
def slide():
    # Use two swept solids, then check the access corridor with the right panel off.
    up=Pos(74,-6,942.5)*Box(100,124,425)
    out=Pos(234,-6,972.5)*Box(420,124,365)
    # top of pack during lift is 1155. Roof, header and front lip must clear it.
    for group,parts in [
        ("rope keep-out",[Pos(0,0,900)*Cylinder(15,750)]),
        ("posts",[Pos(130,y,957)*Cylinder(12.5,742) for y in (-130,130)]),
        ("panel ears",[Pos(165,y,z)*Box(10,24,26) for y in (-88,88) for z in (730,1240)]),
        ("case, roof and hood",[Pos(15,0,940)*Box(4,148,506),Pos(78,-73,940)*Box(126,4,506),
            Pos(78,0,1192)*Box(126,148,6),Pos(89,0,1214)*Box(146,192,5),Pos(159,0,1205)*Box(5,192,16)]),
        ("other sheets",[Pos(0,y,985)*Box(284,4,570) for y in (-172,172)]),
        ("lift supports",[Pos(73,88,z)*Box(110,16,16) for z in (692,1120)])]:
        gap=min(a.distance_to(b) for a in [up,out] for b in parts)
        print("Pack to",group,round(gap,2))
        assert gap>0
    # Local hatch frame. Local +X is rear, local Y runs across the back.
    ears=[Pos(167.5,b,z)*Box(5,54,20) for b in (-103,103) for z in (206,454)]
    for y in (-48,48):
        sweep=Pos(242,y,330)*Box(400,84,142)
        obs=ears.copy()
        obs+=[Pos(64,0,z)*Box(22,262,12) for z in (232,441)]
        obs+=[Pos(160,0,459)*Box(5,208,17),Pos(88,0,330)*Box(112,4,192)]
        obs+=[Pos(130,b,348)*Cylinder(12.5,468) for b in (-130,130)]
        obs+=[Pos(170,b*194,z)*Rot(90,0,0)*Cylinder(17,128) for b in (-1,1) for z in (222,304,386,467)]
        obs+=[Pos(161,b*130,345)*Box(22,22,309) for b in (-1,1)]
        obs+=[Pos(91,b*99,351)*Box(132,4,222) for b in (-1,1)]
        obs+=[Pos(179,b*102,330)*Box(8,8,210) for b in (-1,1)]
        obs+=[Pos(179,0,h)*Box(8,212,8) for h in (225,435)]
        obs+=[Pos(265,0,87)*Box(33,195,194)]
        gaps=[sweep.distance_to(o) for o in obs]
        print("Tool sweep at",y,"to ears/beams/lip/divider/posts/sockets",np.round(gaps,1))
        assert min(gaps)>0
    for item, obstacles in [
        ('clear throat',[Pos(171,0,330)*Box(20,196,202)]),
        ('hood and sides', [Pos(91,0,469)*Box(144,208,5),Pos(160,0,459)*Box(5,208,17)]+[Pos(155,y,445)*Box(7,6,38) for y in (-98,98)]),
        ('rim',[Pos(179,0,z)*Box(8,212,8) for z in (225,435)])]:
        gap=min(o.distance_to(e) for o in obstacles for e in ears)
        print('Rear tabs to',item,round(gap,2))
        assert gap>0
    ctrl=Pos(0,-85,404)*Box(120,91,200)
    print("Control case above speaker",ctrl.distance_to(Pos(58,-69,195)*Cylinder(40,58)))
    hatch=Pos(0,-245,404)*Box(136,218,214)
    for name,obs in [('eyes', [Pos(*(p-a*15.5))*Rot(90+np.degrees(np.arcsin(-a[2])),0,0)*Cylinder(45,31) for p,a in eye_axes()]),
        ('panel seats',[Pos(x,-165,z)*Box(24,10,26) for x in (-88,88) for z in (315,445)]),
        ('brace crossbar',[Pos(0,-150,260)*Box(260,12,12)])]:
        gap=min(hatch.distance_to(o) for o in obs)
        print("Brow opening to",name,round(gap,2))
        assert gap>0
def mass():
    leg=2*sum(length(p) for p in legs)/1000
    short=length(palp)*2/1000
    print('Leg paths m',np.round([length(p)/1000 for p in legs],3),round(leg,3),'palps',round(short,3))
    for L,n,d in [(leg,8,56),(short,2,42)]:
        wire=(L+.25*n)*pi*.0008**2*7850
        foam=L*pi*(d**2-28**2)*.25e-6*35
        print('wire, foam kg',round(wire,3),round(foam,3))
    dry=[6.71,.71,2.39,1.22,.38,2.70,.44,2.12,1.04,.66,.52,.60,1.25,1.98,.30]
    print('dry, wet + 2.5',round(sum(dry),2),round(sum(dry)+2.5,2))
    costs=[585,450,380,310,65,43,15,30,110,65,180,130,135,180,25,70,85,75,75,4,95,215,45,160,95,180]
    print('USD',sum(costs))
def loads():
    W=32*9.81
    print('N static, handling, seat/4, /2',W,2*W,W/2,W)
    for v in [10,15,20]:
        p=.5*1.225*1.3*v*v
        F=p*4.1
        print('m/s, pressure, wind, reaction',v,*np.round([p,F,hypot(2*W,F)],2))
    p=.5*1.225*1.3*225
    F=p*4.1
    R=hypot(2*W,F)
    couple=F*1.5/.26
    print('fixed moment, couple, post, stress, socket',np.round([F*1.5,couple,couple+W,(couple+W)/110.74,F/(pi*25*36)],3))
    print('foot, plate, knot',np.round([R*130/2945.6,R*130/2222.93,R*46/4/(66*10**2/6),R/(pi*(40**2-14**2)/4)],3))
    for L,d in [(1.9,.056),(length(palp)/1000,.042)]:
        print('drag, rigid tip moment if unsupported',np.round([p*L*d,p*d*L*L/2],3))
    for d in [1.6,2.0,2.5]:
        print('diameter, yield Nm, axial N if 250 MPa',d,round(250*pi*d**3/32000,3),round(250*pi*d*d/4))
if __name__=='__main__':
    solids()
    envelope()
    crown()
    fit()
    slide()
    mass()
    loads()
