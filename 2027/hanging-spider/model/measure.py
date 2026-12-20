"""Engineering checks, in mm. Needs build123d and scipy."""
from math import pi,sqrt,hypot
from form import *
from build123d import Cylinder,Pos,Rot,Box,Align
def cylinder(p,r,d,rot=(0,0,0)):
    return Pos(*p)*Rot(*rot)*Cylinder(r,d)
def sleeve():
    # Socket body local to a through-post. Rail seats 20 mm from post axis.
    o=cylinder((0,0,0),17.5,46)
    for i in [0,90]:
        o+=Rot(0,0,i)*cylinder((33,0,0),17.5,46,(0,90,0))
    o-=cylinder((0,0,0),12.7,50)
    for i in [0,90]:
        o-=Rot(0,0,i)*cylinder((40,0,0),12.7,40,(0,90,0))
    return o
def solids():
    c=sleeve()
    assert c.is_valid
    print('Hub extents',tuple(round(x,2) for x in c.bounding_box().size),'volume cm3',round(c.volume/1000,2),'16 at 1.25 g/cm3 kg',round(c.volume*.00000125*16,3))
    for q in [cylinder((0,0,0),12.5,65),cylinder((45,0,0),12.5,50,(0,90,0)),cylinder((0,45,0),12.5,50,(90,0,0))]:
        assert (c&q).volume<1e-5 if (c&q) else True
    print('Post and rail envelope clearance, no hard overlap')
    # Lid with flanges. Test straight removal +X. Occupied sweep includes the start.
    lid=Pos(331,0,332)*Box(398,140,250)
    pack=Pos(310,0,332)*Box(430,94,168)
    fixed=[Pos(130,y,348)*Cylinder(12.5,468) for y in (-130,130)]
    fixed += [Pos(165,y,z)*Box(10,24,26) for y in (-88,88) for z in levels[0]]
    fixed += [Pos(194,170,z)*Rot(0,90,0)*Cylinder(17,128) for z in (222,304,386,467)]
    for name,m in [('Former cheek lid reference',lid),('Former tray reference',pack)]:
        print(name,'minimum distance to posts, pads, socket tubes during pull',min(round(m.distance_to(x),3) for x in fixed))
        assert min(m.distance_to(x) for x in fixed)>0
def envelope():
    areas=[0,0]
    for k in [0,1]:
        for n in range(4):
            g=skin(k,n,105 if k else 87,165 if k else 135)
            a,f,z=basis(n)
            u=g[:-1,1:]-g[:-1,:-1];v=g[1:,:-1]-g[:-1,:-1]
            areas[k]+=np.linalg.norm(np.cross(u,v),axis=-1).sum()/1e6
            if n==1 and k==0:
                print('Right cheek max rear reach mm',round(np.max(g[:,:,1]),2),'min depth at plate grid')
                for h in levels[k]:
                    row=g[np.argmin(abs(g[:,0,2]-h))]
                    print(h,'tool reaches past board mm',np.round(np.interp([-88,88],row@a,row@f)-174,1))
                # Lower eye-side contact and rear returns along the cheek extraction.
                # Sample a 12 mm radial wall for each face at matched heights.
                for q in (0,2):
                    other=skin(0,q,87,135)
                    gaps=[]
                    for j,row in enumerate(g):
                        A=row[:,:2];B=other[j,:,:2]
                        A=np.concatenate([A-d*A/np.linalg.norm(A,axis=1)[:,None] for d in [0,6,12]])
                        B=np.concatenate([B-d*B/np.linalg.norm(B,axis=1)[:,None] for d in [0,6,12]])
                        d=A[:,None,:]-B[None,:,:]
                        gaps.append(np.hypot(np.maximum(d[:,:,0],0),d[:,:,1]).min())
                    print('Min distance in straight cheek pull to',('front' if not q else 'rear'),'sampled foam',round(min(gaps),2))
            if k==0 and n==2:
                print('Rear skin depths over plate centre range',np.round([np.min((g[np.logical_and((abs(g@a)<106),((g@z)>192)&((g@z)<473))])@f)]))
    print('Textured areas m2 cephalothorax and abdomen',np.round(areas,3),'total',round(sum(areas),3))
    print('Foam at model depths L',round(areas[0]*12+areas[1]*16,2))
def budget():
    l=(4*468+4*742+16*220)*.001
    print('Carbon m, kg, stock cost',l,l*.1685,9*65)
    A=pi*(25**2-22**2)/4;I=pi*(25**4-22**4)/64
    print('A, I, ideal Euler',round(A,2),round(I,1),round(pi**2*64000*I/742**2))
    print('Plate area m2',4*(.212*.281+.284*.570))
    for b in (20,30):
        print('foot RHS width, 2 lengths kg, Z',b,round((b*40-(b-4)*36)*620*2.70e-6,3),round((b*40**3-(b-4)*36**3)/240,2))
    print('foot plate kg',round((86*80-pi*7**2)*10*2.7e-6,3))
    for v in (10,15,20):
        p=.5*1.225*1.3*v*v
        print('v p F R',v,*np.round([p,4*p,hypot(4*p,22*19.62)],2))
if __name__=='__main__':
    solids();envelope();budget()
    installed=[1.41,1.25,.95,1.0,1.35,.75,.71,2.39,1.22,3.5,2.5,1.3]
    print('frame, dry, wet kg',*[round(x,2) for x in (sum(installed[:6]),sum(installed),sum(installed)+2.5)])
    print('USD materials',sum([585,450,380,310,220,740]))
    W=22*9.81
    wind=4*.5*1.225*1.3*15**2
    R=hypot(2*W,wind)
    print('W, twice, combined, wind couple/0.26m',*np.round([W,2*W,R,wind*1.5/.26],2))
    print('one post area stress and socket shear N/mm2',round((wind*1.5/.26+W)/110.74,2),round(wind/(pi*25*36),3))
    print('foot transverse, longitudinal, plate MPa',*np.round([R*130/2945.6,R*130/2222.93,R*46/4/(66*10**2/6)],1))
