"""Bench gauges only. Millimetres. Never use these prints as hanging hardware."""
from pathlib import Path
import csv,math
import trimesh
from build123d import Box,Cylinder,Pos,Rot,export_step,export_stl
from measure import sleeve
out=Path(__file__).resolve().parents[1]/'bench'
out.mkdir(exist_ok=True)
def save(name,obj):
    assert obj.is_valid and len(obj.solids())==1
    obj=Pos(0,0,-obj.bounding_box().min.Z)*obj
    assert max(tuple(obj.bounding_box().size))<256
    export_step(obj,out/(name+'.step'))
    export_stl(obj,out/(name+'.stl'),tolerance=.025,angular_tolerance=.12)
    t=trimesh.load_mesh(out/(name+'.stl'))
    print(name,'mm',t.extents.round(3),'volume cc',round(t.volume/1000,2),'watertight',t.is_watertight,'bodies',t.body_count)
    assert t.is_volume and t.body_count==1
# Socket root drain slots under the unoccupied inboard ends of both rail bores.
corner=sleeve()
for a in (0,90):
    corner-=Rot(0,0,a)*Pos(19.5,0,-11)*Box(3.5,4,25)
save('wet-corner',corner)
# One normal face, 40 mm from post centre. Trial collar independent of corner.
# The square slot accepts a hex nut with flats parallel to the slot ceiling.
ang=math.degrees(math.atan2(25,35))
ear=Cylinder(17.5,30)+Pos(17.5,12.5,0)*Rot(0,0,ang)*Box(math.hypot(35,25),14,22)
ear+=Pos(42,33,0)*Box(24,14,26)
ear-=Cylinder(12.7,34)
ear-=Pos(42,26,0)*Rot(90,0,0)*Cylinder(2.75,44)
ear-=Pos(46,30.5,0)*Box(18,4.5,8.4)
# Check post clearance, screw line and nut insertion with an independent gauge.
for gauge in (Cylinder(12.5,40),Pos(42,26,0)*Rot(90,0,0)*Cylinder(2.5,46),Pos(46.8,30.5,0)*Box(19,4,8)):
    overlap=ear & gauge
    assert not overlap or overlap.volume<1e-5
save('panel-ear',ear)
# A removable pilot through the G10 washer, assembled from two halves.
# Spigots sit INSIDE post IDs. Tube walls bear directly on washer faces.
pilot=Cylinder(10.75,12)-Cylinder(6.5,15)
pilot+=Pos(0,0,-6.9)*Cylinder(8,1.8)
pilot-=Cylinder(6.5,24)
for a in [0,90]:pilot-=Rot(0,0,a)*Pos(10,0,0)*Box(5,3,19)
save('waist-pilot-half',pilot)
seat=Cylinder(17,4)-Cylinder(8.1,5)
save('washer-pattern',seat)
# Bore ladder, one 8 mm slice to screen shrinkage before making whole hubs.
block=Box(106,36,8)
for x,r in zip((-34,0,34),(12.6,12.7,12.8)):block-=Pos(x,0,0)*Cylinder(r,12)
block-=Pos(-52,16,0)*Cylinder(3,12)
save('bore-ladder',block)
# Locator plate, square holes register the 5050 packages. Fit buttons behind.
def mask(pitch,tag):
    form=Cylinder(40,1.6)
    pts=[]
    for row in range(7):
        count=7-abs(3-row)
        for j in range(count):
            i=count-1-j if row%2 else j
            x=(i-(count-1)/2)*pitch
            y=(3-row)*pitch*math.sqrt(3)/2
            assert math.hypot(abs(x)+3.1,abs(y)+3.1)<40
            pts.append([len(pts),row+1,round(x,3),round(y,3)])
            form-=Pos(x,y,0)*Box(6.2,6.2,6)
    assert len(pts)==37
    form-=Pos(0,40,0)*Cylinder(1.5,5)
    save('eye-mask-'+tag,form)
    with (out/('pixels-'+tag+'.csv')).open('w') as f:
        w=csv.writer(f);w.writerow(['DIN order','row','right from centre mm','above centre mm']);w.writerows(pts)
    print(tag,'centre indices',*[min(pts,key=lambda p:(p[2]-pitch*j)**2+p[3]**2)[0] for j in (-2,0,2)])
mask(10,'10')
mask(10.8,'10p8')
save('diffuser-gap',Cylinder(43,9)-Cylinder(40,10))
