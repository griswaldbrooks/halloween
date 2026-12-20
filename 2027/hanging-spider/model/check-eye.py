from pathlib import Path
import csv,math,sys,types,runpy
b=Path(__file__).resolve().parents[1]/'bench'
for m in ('board','digitalio','neopixel'):
    sys.modules[m]=types.ModuleType(m)
demo=runpy.run_path(str(b/'eye_demo.py'))
for tag,pitch in [('10',10),('10p8',10.8)]:
    with (b/('pixels-'+tag+'.csv')).open() as f:points=list(csv.reader(f))[1:]
    for d in (-1,0,1):
        frame=list(demo['pattern'](d))
        assert len(frame)==len(points)==37
        on=[i for i,c in enumerate(frame) if c==(96,48,16)]
        correct=[int(i) for i,row,x,y in points if math.hypot(float(x)-2*d*pitch,float(y))<pitch+.01]
        assert len(on)==7 and on==correct
        print(tag,d,on,'estimated mA',round(37+20*sum(map(sum,frame))/255,1))
