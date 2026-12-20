from form import *
import sys
from math import sin,cos,pi
from mathutils import Vector
def backing(k,n,t,bolted=True):
    a,f,z=basis(n)
    w,h,H=blank(k,n)
    rear=not k and n==2
    if rear:
        for x in [-102,102]:
            box(t+f*172+a*x+z*330,[8,4,202],board,1)
            box(t+f*179+a*x+z*330,[8,8,210],teal,1)
        for l,hh in [(210.5,37),(452,42)]:
            box(t+f*172+z*l,[212,4,hh],board,1)
        for l in (225,435):box(t+f*179+z*l,[212,8,8],teal,1)
        box(t+f*191+z*330,[192,12,196],shadow,3)
    elif not k and not n:
        box(t+f*172+z*244.5,[212,4,105],board,1)
        for x in [-87,87]:box(t+f*172+a*x+z*385,[38,4,176],board,1)
    else:box(t+f*172+z*H,abs(a)*w+abs(f)*4+z*h,board,1)
    for l in ((206,454) if rear else (315,445) if k==0 and n==0 else levels[k]):
        for s in [-1,1]:
            p=t+a*88*s+z*l
            rod(p+f*174,p+f*176,10 if rear else 12,steel)
            if bolted:
                rod(p+f*176,p+f*181,6,amber)
            else:rod(p+f*176,p+f*177,3,ink)
def cheeks(k,n,t):
    a,f,z=basis(n)
    P=skin(k,n,65,128,False)
    # Three hollow-carve depth templates. Leave channels around the screw wells.
    for s in ([-106,0,106] if k and n==0 else [-57,0,57]):
        if mode=="lens" and s>0:continue
        arr=[]
        for q in P:
            h=q[0,2]
            if not k and n==2 and 221<=h<=439:continue
            if not k and n==0 and h>=297:continue
            val=np.interp(s,q@a,q@f)
            if k and not n and not s and 750<h<955:continue
            if val>191 and levels[k][0]-26<h<levels[k][1]+26:
                arr.append([t+s*a+z*h+d*f for d in (174,val-(16 if k else 12))])
        if arr:
            for chunk in np.split(np.array(arr),np.where(np.diff(np.array(arr)[:,0,2])>40)[0]+1):
                if len(chunk)>1:solid('rib',chunk,rib,9,smooth=False)
def frame(k,t=np.zeros(3),bay=True,open_case=False):
    bot,top=stack[k]
    def v(x,y,z):return t+[x,y,z]
    for s in [-1,1]:
        for h in [-1,1]:
            x,y=s*130,h*130
            rod(v(x,y,bot),v(x,y,top),12.5,carbon,32)
            for j in (bot+24,top-24):
                rod(v(x,y,j-23),v(x,y,j+23),17.5,teal)
                for a,b in [(s,0),(0,h)]:
                    rod(v(x-a*12,y-b*12,j),v(x-a*56,y-b*56,j),17.5,teal)
            for j in (levels[k]+(315,) if k==0 and h==-1 else levels[k]):
                rod(v(x,y,j-15),v(x,y,j+15),16,teal)
                for a,b in [(s,0),(0,h)]:
                    if not k and h==-1 and ((j==315 and a) or (j==220 and b)):continue
                    if not k and b==1:
                        # A thin return from the socket bank to the rear sheet.
                        l=206 if j==220 else 454
                        box(v(s*103,167.5,l),[54,5,20],teal,1)
                        continue
                    f=np.array([a,b,0])
                    p=v(a*170 if a else x/130*88,b*170 if b else y/130*88,j)
                    rod(v(x,y,j),p-f*9,10,teal)
                    box(p-f*5,[24-14*abs(a),24-14*abs(b),26],teal)
                    rod(p-f*1,p+f*1,5,steel)
            if not k:
                box(v(x,y,584),[34,34,4],linen)
                box(v(x,y,112),[34,34,4],linen)
    for s in [-1,1]:
        for h in [bot+24,top-24]:
            rod(v(-110,s*130,h),v(110,s*130,h),12.5,carbon)
            rod(v(s*130,-110,h),v(s*130,110,h),12.5,carbon)
        if not k:
            box(v(0,s*130,90),[310,30,40],steel)
            box(v(s*23,0,50),[20,310,40],steel)
            box(v(s*130,161,345),[22,22,309],teal)
            for j in [222,304,386,467]:
                rod(v(s*130,130,j),v(s*130,161,j),10,teal)
                rod(v(s*130,170,j),v(s*228,170,j),13,teal)
                rod(v(s*215,170,j),v(s*250,170,j),16,linen)
                ball(v(s*250,170,j),16,linen)
                rod(v(s*250,170,j),v(s*250,209,j),16,linen)
                rod(v(s*250,209,j),v(s*250,210,j),11,ink)
    for axis in [-1,1]:
        if k:rod(v(-130*axis,150,bot+35),v(130*axis,150,top-35),2.5,steel)
        else:
            rod(v(150,-130*axis,bot+35),v(150,130*axis,top-35),2.5,steel)
            rod(v(130*axis,-150,bot+35),v(0,-150,260),3,steel)
            rod(v(130*axis,-150,260),v(0,-150,260),6,teal)
        rod(v(-150,-130*axis,bot+35),v(-150,130*axis,top-35),2.5,steel)
    if not k:
        box(v(0,0,25),[86,80,10],steel)
        ball(v(0,0,0),21,rope)
        rod(v(0,0,-64),v(0,0,584),5,rope)
        palps(t,finish=False)
        if bay:
            # Rotate the two-cartridge unit to face the back.
            start=set(bpy.context.scene.objects)
            twin(mode=='twin')
            parts=set(bpy.context.scene.objects)-start
            root=bpy.data.objects.new("rear tray",None)
            bpy.context.collection.objects.link(root)
            for part in parts:part.parent=root
            root.rotation_euler.z=pi/2
            # Gasketed power drawer above the speakers on the opposite wall.
            box(v(0,-85,404),[120,91,200],ink,6)
            box(v(0,-131,404),[120,8,200],steel)
            for y in [-58,58]:
                rod(v(y,-69,224),v(y,-69,166),40,carbon)
                rod(v(y,-69,166),v(y,-69,161),45,steel)
    else:
        rod(v(0,0,586),v(0,0,1510),5,rope)
        for j in [-1,1]:rod(v(j*130,-130,1316),v(-j*130,130,1316),4,teal)
        ball(v(0,0,1316),19,teal)
        loop=[v(199*cos(a),199*sin(a),1340) for a in np.linspace(0,2*pi,65)]
        strokes([loop],7,rib)
        for r in sides:
            rod(t+[0,0,1304]+130*r,t+[0,0,1340]+199*r,8,teal)
            strokes([[t+[0,0,h]+d*r for d,h in [(199,1340),(176,1410),(112,1460),(45,1474)]]],9,rib)
        strokes([[v(45*cos(a),45*sin(a),1474) for a in np.linspace(0,2*pi,65)]],7,rib)
def battery(pull=0):
    # 100 across x, 124 deep toward yard. The frame datum is 20 below plate.
    for z in (692,1120):
        box([73,88,z],[110,16,16],steel)
        rod([130,130,z],[130,88,z],9,teal)
        rod([30,88,z],[30,104,z],8,teal)
    rod([30,104,610],[30,104,1120],9,teal)
    rod([30,104,610],[30,130,610],10,teal)
    box([74,73,915],[108,6,438],board)
    box([74,63,907],[74,14,374],carbon)
    box([15,0,940],[4,148,506],steel)
    box([78,0,685],[126,148,6],steel)
    box([78,-73,940],[126,4,506],board)
    box([78,0,1192],[126,148,6],steel)
    box([89,0,1214],[146,192,5],steel)
    box([159,0,1205],[5,192,16],steel)
    x=74+pull
    z=912.5+(60 if pull else 0)
    box([x,-6,z],[100,124,365],amber,9)
    box([x+50,-6,z],[3,36,216],shadow,1)
    rod([x+50,32,z+125],[x+55,32,z+125],10,steel)
    if not pull:
        for h in [820,1005]:
            box([128,0,h],[7,146,24],teal)
            box([134,-48,h],[8,32,26],steel)
    else:
        for y in [-55,45]:
            for i in range(1,13,2):
                rod([95+pull*i/14,y,972],[95+pull*(i+1)/14,y,972],1.7,teal)
def twin(show=False):
    for z in [232,441]:
        box([64,0,z],[22,262,12],teal)
    box([27,0,330],[6,196,220],carbon)
    for z in [232,441]:box([46,0,z],[44,20,12],teal)
    # Drip lips and two upright splashes, outside the horizontal pull.
    box([91,0,469],[144,208,5],steel)
    for side in [-1,1]:
        box([91,side*99,351],[132,4,222],board)
        box([155,side*98,445],[7,6,38],steel)
    box([160,0,459],[5,208,17],steel)
    box([20,0,410],[4,208,114],steel)
    box([88,0,330],[112,4,192],board)
    for y in [-48,48]:
        z=330
        box([35,y,z],[10,92,174],teal)
        for a in (-36,36):
            for h in [-78,78]: rod([40,y+a,z+h],[43,y+a,z+h],4,steel)
        x=302 if show and y==48 else 88
        box([x,y,z],[84,80,142],ink,8)
        box([x+28,y,z],[32,83,131],paint('679c3c'),6)
        box([x+44,y,z+31],[5,53,28],carbon,2)
        for i in [-15,-5,5,15]:box([x+47,y+i,z+31],[2,6,5],linen,1)
        box([x-46,y,z],[8,58,100],steel,1)
        box([91,y,z-75],[100,84,6],steel,1)
        if x==88:
            box([148,y,330],[4,91,182],carbon if show else teal,2)
            box([152,y,330],[4,78,156],board,3)
            box([156,y,286],[6,44,12],ink,2)
            box([160,y+12,393],[4,9,6],paint('6da744'),1)
            box([137,y,z],[8,89,20],teal)
            for sy in [-1,1]:box([88,y+sy*44,z],[104,4,20],teal)
        else:
            for i in range(6):
                rod([48+i*32,y,330],[65+i*32,y,330],2,teal)
def explode(k):
    gallery()
    ctr=1000 if k else 293
    camera([2200,-2450,ctr+1480],[0,0,ctr],2450 if k else 1790,[1440,1310])
    frame(k)
    if k:
        crown(np.array([0,0,265]))
    for n in range(4):
        t=sides[n]*(745 if k else 488)+[0,0, (1 if n in (2,3) else -1)*(377 if k else 253)]
        facepart(k,n,t,True)
        cheeks(k,n,t)
        a,f,z=basis(n)
        p=z*blank(k,n)[2]+f*170
        for i in range(2,20,2):
            rod(p+t*(i/20),p+t*((i+1)/20),3.2 if k else 2.1,teal)
def dock():
    gallery()
    camera([2050,-2450,965],[284,0,185],1330,[1560,1280])
    frame(0,open_case=True)
    n=1
    t=np.array([178,0,0])
    backing(0,n,t,False)
    a,f,z=basis(n)
    for l in levels[0]:
        for s in [-1,1]:
            p=a*s*88+z*l
            for i in range(0,18,2):rod(p+f*(170+10*i),p+f*(180+10*i),1.15,teal)
            rod(p+f*366,p+f*386,2.5,steel)
            rod(p+f*386,p+f*392,6,amber)
    cheeks(0,n,t+[159,0,0])
    shell=facepart(0,n,t+[353,0,0])
    for l in levels[0]:
        for s in [-1,1]:
            p=a*s*88+z*l+t+[353,0,0]
            tool=rod(p+f*150,p+f*305,10,ink,32)
            tool.hide_render=True
            mod=shell.modifiers.new("driver passage","BOOLEAN");mod.object=tool;mod.operation="DIFFERENCE";mod.solver="FAST"
def draw(module):
    globals().update({n:getattr(module,n) for n in ['palps','crown','ball','paint','mesh','solid','rod','box','strokes','facepart','camera','gallery','light','mode','teal','carbon','linen','ink','steel','board','shadow','rib','amber','rope','crust','glass','lens','rubber','bpy']})
    if mode in ('upper','lower'):explode(int(mode=='upper'))
    if mode=='cheek':dock()
    if mode=='sockets':
        gallery()
        frame(0)
        camera([590,-1760,370],[0,0,172],790,[1050,1180])
    if mode=='twin':
        gallery()
        frame(0)
        # Expose one bay and the other shut. Rear service subframe.
        for x in [-102,102]:box([x,179,330],[8,8,210],teal)
        for z in [225,435]:box([0,179,z],[212,8,8],teal)
        for x in [-70,70]:
            strokes([[[x,180,225],[x,246,207],[x,265,180]]],3,ink)
        box([0,265,87],[195,33,194],shadow,4)
        for x in [-70,70]:
            rod([x,280,160],[x,289,160],12,steel)
            box([x,290,160],[18,4,5],ink)
        for n in [0,1,3]:backing(0,n,np.zeros(3))
        camera([-420,1930,540],[0,95,288],768,[1180,1080])
    if mode=='swap':
        gallery()
        frame(1)
        battery(320)
        for n in (0,2,3):backing(1,n,np.zeros(3))
        camera([1650,-890,1340],[125,0,926],880,[1180,1080])
    if mode=='lens':
        gallery()
        frame(1)
        backing(1,0,np.zeros(3))
        cheeks(1,0,np.zeros(3))
        module.window(np.zeros(3),True)
        for n in [2,3]:facepart(1,n)
        facepart(0,0)
        # Show an open right side to reveal the bracket
        camera([1680,-1530,1050],[0,-313,805],850,[1130,1090])
