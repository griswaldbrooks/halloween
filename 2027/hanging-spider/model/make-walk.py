from pathlib import Path
import base64,json
from details import legs,palp,eye_axes
from form import profiles
here=Path(__file__).resolve().parent
d=here.parent
s=(here/'walk.html').read_text()
model=dict(legs=legs,palp=palp,body=profiles,eyes=[p.tolist() for p,a in eye_axes()])
s=s.replace('__MODEL__',json.dumps(model)).replace('__FACE__',base64.b64encode((d/'figures/walkface.webp').read_bytes()).decode())
for n,k in [('tracker','TRACKER'),('yard','YARD'),('walk-ui','UI')]:
    s=s.replace('__'+k+'__',(here/(n+'.js')).read_text())
(d/'simulation.html').write_text(s)
