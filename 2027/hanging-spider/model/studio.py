"""Render stills from the panel lofts. Run in bpy 4.5 with scipy, numpy."""
from pathlib import Path
from form import *
from math import pi,sin,cos,sqrt
import bpy
from mathutils import Vector
import bpy,sys,random,tempfile
here=Path(__file__).resolve().parent
mode=sys.argv[1]
quick='quick' in sys.argv
gaze=mode in ('left','centre','right','walkface')
night=mode=='yard' or gaze
side=mode=='profile'
lit=night or mode=='brood'
random.seed(24)
bpy.ops.wm.read_factory_settings(use_empty=True)
S=bpy.context.scene
S.render.engine='CYCLES'
S.cycles.samples=4 if quick else (18 if lit or side else 12)
S.cycles.use_denoising=True
S.cycles.max_bounces=3
S.cycles.sample_clamp_indirect=3
S.render.threads_mode='FIXED'
S.render.threads=14
S.render.film_transparent=not (lit or side)
S.render.image_settings.color_mode='RGBA'
S.render.image_settings.color_depth='8'
S.view_settings.view_transform='AgX'
S.view_settings.look='AgX - Medium High Contrast'
W=S.world=bpy.data.worlds.new('sky')
W.use_nodes=True
bg=W.node_tree.nodes['Background']
bg.inputs[0].default_value=(.018,.022,.043,1) if lit else ((.49,.68,1,1) if side else (.78,.82,.9,1))
bg.inputs[1].default_value=.56 if lit else (.55 if side else .8)
def col(h):
    return tuple((int(h[i:i+2],16)/255)**2.2 for i in (0,2,4))+(1,)
def paint(h,rough=.54,metal=0,glow=0):
    m=bpy.data.materials.new(h)
    m.use_nodes=True
    b=m.node_tree.nodes.get('Principled BSDF')
    b.inputs['Base Color'].default_value=col(h)
    b.inputs['Roughness'].default_value=rough
    b.inputs['Metallic'].default_value=metal
    b.inputs['Emission Color'].default_value=col(h)
    b.inputs['Emission Strength'].default_value=glow
    return m
def textured(m,stops,scale,warp,grain,amp,detail=4):
    t=m.node_tree; new=t.nodes.new; L=t.links.new
    b=t.nodes.get('Principled BSDF')
    c=new('ShaderNodeNewGeometry')
    def noise(s,d,w):
        a=new('ShaderNodeTexNoise')
        L(c.outputs['Position'],a.inputs['Vector'])
        a.inputs['Scale'].default_value=s
        a.inputs['Detail'].default_value=d
        a.inputs['Distortion'].default_value=w
        a.inputs['Roughness'].default_value=.61
        return a.outputs[0]
    ramp=new('ShaderNodeValToRGB'); r=ramp.color_ramp.elements
    r.remove(r[1])
    for j,(i,h) in enumerate(stops):
        e=r.new(i) if j else r[0]
        e.position=i;e.color=col(h)
    L(noise(scale,detail,warp),ramp.inputs[0])
    L(ramp.outputs[0],b.inputs[0])
    bump=new('ShaderNodeBump')
    bump.inputs['Strength'].default_value=.83
    bump.inputs['Distance'].default_value=amp
    L(noise(grain,3,.55),bump.inputs['Height'])
    L(bump.outputs[0],b.inputs['Normal'])
    return m
crust=textured(paint('993522',.59),[(.265,'2c130d'),(.41,'7a271b'),(.495,'b6472c'),(.51,'653125'),(.527,'d9a047'),(.57,'f6d562'),(.73,'9b4e27')],4,.95,56,.021)
rubber=textured(paint('4f5050',.88),[(.25,'313031'),(.72,'666365')],52,.3,290,.001)
shadow=paint('351f18'); carbon=paint('27343b',.28,.23); ink=paint('16171c')
teal=paint('147d78'); steel=paint('b7c2c8',.27,.68); linen=paint('ece3c9')
board=paint('becbbe'); rib=paint('dfbd7d'); amber=paint('e28b20'); rope=paint('927345')
glass=paint('ff1116' if night else 'dcd7c7',.13,.14,3 if night else 0)
lens=paint('ff7560' if night else 'f7f2dc',.17,.08,7 if night else 0)
fur=[paint(h,.9) for h in ['47433d','77766e','aea79b','d1cfc3','9e603a']]
def V(p):return Vector(p)*.001
def obj(name,data,mat):
    o=bpy.data.objects.new(name,data)
    S.collection.objects.link(o)
    if mat:data.materials.append(mat)
    return o
def mesh(name,points,faces,m,smooth=False):
    me=bpy.data.meshes.new(name)
    me.from_pydata((np.asarray(points)*.001).tolist(),[],faces)
    me.update()
    if smooth: me.polygons.foreach_set('use_smooth',np.ones(len(faces),dtype=bool))
    return obj(name,me,m)
def solid(name,P,m,depth=0,edge=0,smooth=True):
    a,b,_=P.shape
    j=np.arange(a*b).reshape(a,b)[:-1,:-1].flatten()
    faces=np.stack([j,j+1,j+b+1,j+b],axis=-1)
    o=mesh(name,P.reshape(-1,3),faces.tolist(),m,smooth)
    if depth:
        mod=o.modifiers.new('hollow wall','SOLIDIFY')
        mod.thickness=depth*.001;mod.offset=-1
        mod.use_quality_normals=True
    if edge: bevel(o,edge)
    return o
def bevel(o,d):
    b=o.modifiers.new('rounds','BEVEL');b.width=d*.001;b.segments=3
    b.harden_normals=True
def box(p,d,m,e=2):
    a=np.array([[x,y,z] for z in (-.5,.5) for x,y in [(-.5,-.5),(.5,-.5),(.5,.5),(-.5,.5)]])
    o=mesh('block',a*d+p,[(3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],m)
    if e:bevel(o,e)
    return o
def rod(a,b,r,m,n=20,r2=None):
    a,b=V(a),V(b)
    q=(b-a).to_track_quat('Z','Y')
    data=[(a+q@Vector((cos(i*2*pi/n)*r*.001,sin(i*2*pi/n)*r*.001,0)))*1000 for i in range(n)]
    r=r if r2==None else r2
    data+=[(b+q@Vector((cos(i*2*pi/n)*r*.001,sin(i*2*pi/n)*r*.001,0)))*1000 for i in range(n)]
    o=mesh('tube',data,[(i,(i+1)%n,(i+1)%n+n,i+n) for i in range(n)]+[tuple(range(n))[::-1],tuple(range(n,2*n))],m,True)
    for f in o.data.polygons[-2:]:f.use_smooth=False
    return o
spheres={}
def ball(p,r,m,axis=None):
    if m not in spheres:
        bpy.ops.mesh.primitive_uv_sphere_add(segments=32,ring_count=18,radius=1)
        o=bpy.context.object
        spheres[m]=o.data;o.data.materials.append(m)
        for f in o.data.polygons:f.use_smooth=True
    else:o=obj('round',spheres[m],None)
    o.location=V(p)
    o.scale=V(r if hasattr(r,'__len__') else [r]*3)
    if axis is not None:o.rotation_euler=Vector(axis).to_track_quat('Z','Y').to_euler()
    return o
def strokes(lines,r,m,smooth=True):
    cu=bpy.data.curves.new('fibres','CURVE')
    cu.dimensions='3D';cu.resolution_u=5;cu.bevel_depth=r*.001;cu.bevel_resolution=1
    for pts in lines:
        if smooth:
            sp=cu.splines.new('BEZIER');sp.bezier_points.add(len(pts)-1)
            for p,v in zip(sp.bezier_points,pts):
                p.co=V(v);p.handle_left_type='AUTO';p.handle_right_type='AUTO'
        else:
            sp=cu.splines.new('POLY');sp.points.add(len(pts)-1)
            for p,v in zip(sp.points,pts):p.co=(*V(v),1)
    return obj('fibres',cu,m)
def light(p,aim,w,d,h):
    l=bpy.data.lights.new('softbox','AREA' if d else 'POINT')
    l.energy=w*(.16 if night else 1);l.color=col(h)[:3]
    if d:l.shape='DISK';l.size=d*.001
    else:l.shadow_soft_size=.04
    o=obj('key',l,None);o.location=V(p);o.rotation_euler=(V(aim)-V(p)).to_track_quat('-Z','Y').to_euler()
def camera(p,target,width,res,lens=0):
    c=bpy.data.cameras.new('view')
    S.camera=o=obj('camera',c,None)
    o.location=V(p);o.rotation_euler=(V(target)-V(p)).to_track_quat('-Z','Y').to_euler()
    c.sensor_fit='HORIZONTAL'
    if lens:c.lens=lens
    else:c.type='ORTHO';c.ortho_scale=width*.001
    S.render.resolution_x,S.render.resolution_y=res
    S.render.resolution_percentage=50 if quick else 100

import details
def eyes(t):
    red=paint('db0a12',.22,.12,1.36)
    hot=paint('ffb764',.16,.09,6)
    band=paint('ff390a',.22,.08,4)
    for p,a in details.eye_axes():
        p=p+t
        rod(p-a*31,p,45,ink,56)
        rod(p,p+a*2,41,steel,56)
        ball(p+a*2,[40,40,13],red if night else glass,a)
        if night and mode!='walkface':
            offset={'left':-20,'right':20}.get(mode,0)
            b=p+a*13+[offset,0,0]
            ball(b,[16,16,4],band,a)
            ball(b+a*2,[12,12,4],hot,a)
    if night:light([0,-365,140],[0,0,0],0.5,0,'ff2612')
def window(t,carrier=False):
    # Lens at 860 above chin datum. Rain peak above the black recess.
    a=np.array([0.,-cos(16*pi/180),-sin(16*pi/180)])
    b=t+[0,-480,860]
    if carrier:
        box(t+[0,-388,875],[130,110,96],carbon,7)
        for s in [-1,1]:
            box(t+[s*53,-254,850],[12,165,20],teal)
            box(t+[s*53,-178,850],[36,8,86],teal)
            rod(t+[s*53,-178,886],t+[s*53,-335,849],4,steel)
        strokes([[t+[0,-380,826],t+[0,-360,783],t+[0,-200,775],t+[0,-143,750],t+[0,-110,674]]],5,amber)
    rod(b-a*55,b+a*4,20,shadow)
    rod(b,b+a*5,16,ink)
    rod(b+a*5,b+a*6,13,paint('213440',.18,.26),48)
    ball(b+a*6,[6,6,2],paint('0e131b',.15,.53),a)
    box(b+[0,8,29],[72,66,6],shadow,2)
    for s in (-1,1): box(b+[s*34,8,19],[5,66,20],shadow,1)
def crown(t=np.zeros(3)):
    # One cap. Join the four surface grids around the rope opening.
    u,v=np.meshgrid(np.linspace(0,1,95),np.linspace((1346-600)/902,1,56))
    P=np.concatenate([face(1,n,u,v)[:,:-1] for n in range(4)],axis=1)
    P=np.concatenate([P,P[:,:1]],axis=1)
    from scipy.ndimage import map_coordinates
    rough=map_coordinates(np.random.default_rng(9).normal(size=(60,60,60)),np.moveaxis(P/15,-1,0),order=2,mode='grid-wrap')
    P[:,:,:2]*=1+(rough*4*np.minimum(1,(1502-P[:,:,2])/26)*np.minimum(1,(P[:,:,2]-1346)/18)/np.linalg.norm(P[:,:,:2],axis=2))[:,:,None]
    solid('one crown',P+t,crust,16)
def palps(t=np.zeros(3),show_mount=True,finish=True):
    for s in [-1,1]:
        p=details.mirror(details.palp,s)+t
        if show_mount:
            # Split saddle on the front transverse aluminium foot, free of post seats.
            box(t+[s*78,-130,90],[32,40,48],teal,3)
            rod(t+[s*78,-130,66],p[0],13,amber)
            rod(p[0],p[0]+[0,0,-30],13,amber,32)
            rod(p[0]+[0,0,-20],p[1],16,linen,32)
            ball(p[1],16,linen)
            rod(p[1],p[1]+[0,-42,0],16,linen,32)
            rod(p[0]+[-21,0,-30],p[0]+[21,0,-30],3,steel)
        strokes([[p[1]+[0,-36,0],*p[2:]]],21,rubber)
        ball(p[-1],21,rubber)
        if finish:
            cuff(p[3],p[4]-p[2],65,25)
        else:
            ball(p[3],[30,30,45],rubber,p[4]-p[2])
        strokes([[p[-1],p[-1]+[-s*9,14,10],p[-1]+[-s*4,24,8],p[-1]+[s*12,26,-6]]],1.2,steel)
def facepart(k,n,t=np.zeros(3),detail=False):
    a,f,z=basis(n)
    p=skin(k,n,105 if k else 87,165 if k else 135)
    if k:p=p[p[:,0,2]<=1334]
    outer=solid('carved foam',p+t,crust,16 if k else 12)
    if night or side:
        q=p.copy()
        q[:,:,:2]*=.90
        q+=a*np.linspace(-26,26,q.shape[1])[None,:,None]
        solid('recessed dark return',q+t,shadow,3)
    if n==0 and not k:eyes(t)
    if n==0 and k:window(t,detail)
    if detail:
        from technical import backing
        backing(k,n,t)
    return outer
def cuff(p,axis,length=140,R=40):
    a=Vector(axis).normalized();q=a.to_track_quat('Z','Y')
    ball(p,[R,R,length*.60],fur[0],a)
    count=130 if quick else 280
    for j,m in enumerate(fur):
        lines=[]
        for i in range((count if j<3 else int(count*.45))):
            angle=random.random()*2*pi
            root=Vector(p)+a*random.uniform(-length*.42,length*.42)
            rad=q@Vector((cos(angle),sin(angle),0));t=a.cross(rad)
            L=random.uniform(25,78)
            line=[root+rad*(R-9)]
            for k in range(1,7):
                f=k/6
                line.append(root+rad*(R+sin(f*1.9)*random.uniform(5,20))+t*random.uniform(-6,6)+Vector((0,0,-L*f))+a*(f*14))
            lines.append(line)
        strokes(lines,.85 if quick else .68,m,False)
def legs():
    for sign in (-1,1):
        paths=details.legs
        for j,pts in enumerate(paths):
            p=np.array(pts,float)
            p[:,0]*=sign
            if sign<0:p[1:,2]+=[7,36,48,20,24][:len(p)-1]
            if side and sign==-1 and j in (1,2):
                rod(p[0],p[0]+[sign*165,0,0],20,linen)
                rod(p[0]+[sign*166,0,0],p[0]+[sign*167,0,0],15,shadow)
                continue
            strokes([p],28 if j!=2 else 26,rubber)
            for i in ([1,2,3,4] if j==0 else [1,3,4] if j!=3 else [1,2]):
                cuff(p[i],p[i+1]-p[i-1],166 if i==1 else 101,40 if i==1 else 35)
def fabric():
    gauze=textured(paint('ebe7da',.94),[(.28,'b9b4ad'),(.68,'fff9eb')],3,.35,107,.001)
    pts=[(-1530,2180),(-645,1550),(0,2540),(550,1540),(1380,2350),(1580,1100),
         (1280,495),(1900,-570),(590,-21),(-365,6),(-1460,-394),(-1112,405),(-1600,1090)]
    # Gather separate folds of the stretched web into the perimeter tie points.
    center=np.array([0,590,675])
    a=np.array([[x,660,z] for x,z in pts],float)
    for i,(p,q) in enumerate(zip(a,np.roll(a,-1,axis=0))):
        u,v=np.meshgrid(np.linspace(0,1,80),np.linspace(.005,1,72))
        target=p+u[:,:,None]*(q-p)
        r=target-center
        d=1-.12*np.sin(u*pi)
        P=center+r*(d*v)[:,:,None]
        P[:,:,1]+=v*(36*np.sin(u*pi*6)+12*np.sin(u*pi*14)+33*np.sin(v*pi*2))+.08*v*(p[0]+q[0])
        solid('gathered cloth',P,gauze)
        strokes([P[:,-1,:][::6],P[-1,:,:][::4]],3,linen)
    if night:
        cable=paint('514640');bulb=paint('ffe0ab',.24,0,5)
        for z in [1070,-105]:
            rod([-3300,415,z],[3300,415,z],4,cable)
            for x in range(-2400,2501,470):
                if z<0 and abs(x)<200:continue
                ball([x,405,z-12],17,bulb)
                light([x,368,z-15],[0,0,0],7,0,'ffdab0')
        ground=textured(paint('382e29',.98),[(.18,'1d1920'),(.8,'6f523d')],9,.7,31,.015)
        box([0,100,-1058],[26000,17000,40],ground)
        light([-1750,-1950,2550],[0,0,600],92,2300,'ffdfc9')
        light([1400,110,1500],[0,0,750],47,900,'ffdfa0')
        light([-1100,150,1550],[-1100,660,900],49,900,'ffefdb')
        light([1100,150,1050],[1100,660,700],38,950,'ffe4c4')
        light([-2300,800,350],[-1800,50,-700],190,1200,'bccffa')
        light([-1350,-1750,-365],[-1300,0,-500],38,1350,'f1e4d7')
        light([900,-1400,-420],[850,0,-250],16,1050,'ebdace')
        light([-270,-970,-420],[0,-215,-117],28,520,"ffdfcd")
def human():
    # Scale figure in profile. Feet -1038, crown +712.
    cloth=paint('8797a1');denim=paint('414957');skinm=paint('caa387');hair=paint('3b332d')
    o=np.array([-1800,15,-1038])
    def p(x,y,z):return o+[x,y,z]
    for i in [-1,1]:
        foot=p(i*116,88*i,95);knee=p(i*60+25,i*81,504);hip=p(0,i*73,913)
        ball(foot+[33,0,-40],[134,63,55],hair)
        rod(foot,knee,59,denim,20,78);ball(knee,78,denim);rod(knee,hip,78,denim,20,102)
    ball(p(0,0,937),[147,172,165],denim)
    rod(p(0,0,934),p(0,0,1395),158,cloth,26,177)
    ball(p(0,0,1360),[175,200,148],cloth)
    ball(p(8,0,1500),77,skinm);ball(p(12,0,1620),[104,92,123],skinm)
    ball(p(-16,0,1650),[102,98,100],hair)
    ball(p(108,0,1635),[22,23,19],skinm)
    for i in [-1,1]:
        a=p(0,i*188,1380);b=p(-37,i*196,1112);c=p(87,i*175,889)
        ball(a,83,cloth);rod(a,b,80,cloth,24,62);ball(b,64,cloth);rod(b,c,64,cloth,24,43)
        ball(c+[17,0,-38],[43,34,76],skinm)
def gallery():
    light([-1700,-2000,2700],[0,0,630],125,650,'fff1df')
    light([1450,-1000,1650],[0,0,610],42,1250,'fffef9')
    light([90,1850,2180],[0,0,700],95,1250,'fff0df')
if night or side:
    for k in [0,1]:
        for n in range(4):facepart(k,n)
    rod([0,0,0],[0,0,3100],7,rope)
    rod([0,0,546],[0,0,606],38,shadow)
    for xx in [-130,130]:
        for yy in [-130,130]:rod([xx,yy,537],[xx,yy,624],13,carbon)
    crown()
    palps()
    legs()
    if not gaze:fabric()
    if gaze:
        light([-370,-1180,790],[0,-260,260],47,500,'ffdfc9')
        light([540,-1120,280],[0,-220,250],28,420,'ffc878')
        camera([0,-3500,12],[0,-100,214],695,[960,700])
    elif night:
        human()
        camera([-5,-8250,364],[-130,0,425],0,[1680,1260],55)
    else:
        camera([-2860,-470,340],[0,-125,749],0,[1200,1600],70)
        gallery()
else:
    from technical import draw
    draw(sys.modules[__name__])
if mode=='walkface':
    S.render.image_settings.file_format='WEBP'
    S.render.image_settings.quality=91
    camera([0,-3500,214],[0,-100,214],695,[960,700])
if lit:
    S.use_nodes=True
    t=S.node_tree;t.nodes.clear()
    a=t.nodes.new('CompositorNodeRLayers')
    g=t.nodes.new('CompositorNodeGlare');g.glare_type='FOG_GLOW';g.quality='HIGH'
    c=t.nodes.new('CompositorNodeComposite')
    t.links.new(a.outputs[0],g.inputs[0]);t.links.new(g.outputs[0],c.inputs[0])
# Keep dates, file names and scene details out of the saved images.
for k in dir(S.render):
    if k.startswith('use_stamp_') and not k.endswith('_note'):setattr(S.render,k,False)
S.render.filepath=str((Path(tempfile.gettempdir()) if quick else here.parent/'figures')/(mode+('.webp' if mode=='walkface' else '.png')))
bpy.ops.render.render(write_still=True)
