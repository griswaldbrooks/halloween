"""Round 3 layout in mm. Shared by Blender and the bench checks."""
import numpy as np
from math import radians,sin,cos
eyespec=[(240,-285,(51,153),14),(138,-244,(63,),20),(42,-219,(48,),25)]
def eye_axes():
    for z,y,xs,d in eyespec:
        for s in (-1,1):
            for w in xs:
                x=s*w
                a=np.array([0.,-cos(radians(d)),-sin(radians(d))])
                yield np.array([x,y+.00086*x*x,z]),a
legs=[
 [(145,170,467),(300,227,544),(434,195,754),(492,172,1260),(297,202,1710),(22,225,2090)],
 [(145,170,386),(387,259,422),(739,251,293),(968,231,384),(872,201,864),(495,219,1235)],
 [(145,170,304),(356,269,224),(772,249,144),(1155,213,-3),(1400,165,-166),(1416,164,-561)],
 [(145,170,222),(248,270,116),(325,210,-74),(258,-28,-378),(84,-104,-576)]]
palp=[(78,-130,48),(78,-130,-34),(78,-202,-34),(118,-248,-80),(115,-267,-144),(65,-276,-198),(27,-289,-172)]
def mirror(p,s):
    return np.asarray(p,dtype=float)*[s,1,1]
def length(p):
    return np.linalg.norm(np.diff(p,axis=0),axis=1).sum()
