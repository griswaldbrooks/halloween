"""Sculpt stations in mm, measured upward from below the chin. Front is -Y.
Each station gives height, half width, distance to front, distance to rear.
The tangential seam shifts as the girth changes. No rotational shell."""
import numpy as np
from scipy.interpolate import PchipInterpolator

profiles = [
    [(12,85,161,161),(25,110,185,185),(32,122,188,188),(75,184,192,193),(104,201,193,196),(120,203,198,200),
     (175,215,226,202),(230,253,260,215),(310,276,282,223),
     (385,273,270,222),(455,254,246,215),(515,223,213,211),
     (550,209,205,204),(562,202,201,201)],
    [(600,206,206,206),(613,230,218,212),(650,321,305,246),(700,387,373,289),
     (780,438,447,301),(860,446,466,307),(966,431,449,293),(1110,391,399,284),
     (1260,340,330,266),(1360,290,268,240),(1440,197,174,182),
     (1490,100,85,87),(1502,36,36,36)]]
# Front, right, rear, left. Positive X is the observer's right in the yard.
def face(k,n,u,v):
    a=np.array(profiles[k])
    z=a[0,0]+v*(a[-1,0]-a[0,0])
    x,f,b=np.moveaxis(PchipInterpolator(a[:,0],a[:,1:])(z),-1,0)
    # Cut broad front cheeks and give the back the returns beside the leg banks.
    s0,s1=(-.77,.45) if not k else (-.805,.77)
    seams=[-np.pi-s0,s0,s1,np.pi-s1,np.pi*2-np.pi-s0]
    theta=seams[n]*(1-u)+seams[n+1]*u
    exp=.81 if k else .72
    def sq(t): return np.sign(t)*np.abs(t)**exp
    X=x*sq(np.cos(theta))
    Y=np.where(np.sin(theta)<0,f,b)*sq(np.sin(theta))
    return np.stack([X,Y,z+u*0],axis=-1)
sides=np.array([[0,-1,0],[1,0,0],[0,1,0],[-1,0,0]],float)
def skin(k,n,N=100,M=170,grain=True):
    """Leave shadow joints. Front and rear return around the head sides."""
    u,v=np.meshgrid(np.linspace(0,1,N),np.linspace(0,1,M))
    p=face(k,n,u,v)
    w=np.linalg.norm(p[:,1,:]-p[:,0,:],axis=-1)[:,None]*(N-1)
    a=np.minimum(.08,(9 if k else 7)/w)
    if n in (1,3) and not k: a*=1.25
    p=face(k,n,u*(1-2*a)+a,v)
    t=p[:,:,:2]
    D=np.linalg.norm(t,axis=2)
    from scipy.ndimage import map_coordinates
    def noise(freq,seed):
        # World coordinates keep the same relief on neighbouring pieces.
        return map_coordinates(np.random.default_rng(seed).standard_normal((60,60,60)),np.moveaxis(p/freq,-1,0),order=2,mode='grid-wrap')
    d=np.minimum(u,1-u)*w
    delta=-np.maximum(0,1-d/18)**2*6
    if grain:
        delta+=(noise(38,20)*4+noise(13,30)*6+noise(6,40)*2.4)*np.minimum(1,d/42)*np.minimum(1, np.minimum(v,1-v)*18)
    t*=1+(delta/D)[:,:,None]
    return fit(k,p)
# Only after the outside was set, fit the boxes inside it.
stack=[(114,582),(586,1328)]
levels=[(220,445),(730,1240)]
def blank(k,n):
    return (284,570,985) if k else (212,281,332.5)
def basis(n):
    f=sides[n]
    return np.array([-f[1],f[0],0]),f,np.array([0,0,1])
# The corner skins need clearance over the through-posts even where the body turns in.
# Preserve width at the cheek but trim inner foam at post seats in the shop.
def fit(k,P):
    x,y,z=P.transpose(2,0,1)
    u=np.max(np.abs(P[:,:,:2]),axis=2)
    b=np.clip((z-34)/29,0,1) if not k else np.clip((1380-z)/48,0,1)
    P[:,:,:2]*=(1+np.maximum(0,(169+5*np.clip((155-z)/40,0,1))/u-1)*b)[:,:,None]
    return P
