"""Screening math, no measured runtimes. Distances are from the rope."""
from math import radians, tan
for name,x,h,pitch in [('Brow',.288,1.408,6),('Abdomen',.480,1.898,16)]:
    low=tan(radians(20.5+pitch))
    print(name,'first visible ground, 1.1 m point, low edge at 2m',*[round(v,3) for v in (x+h/low,x+(h-1.1)/low,h-(2-x)*low)])
    print('height at 5 & 10 m behind 1.75m screen at 2m',*[round(h+(1.75-h)*(d-x)/(2-x),3) for d in (5,10)])
    print('width at 5m optical depth (not rope range)',round(10*tan(radians(33)),3))
# Dynamic load, BMS, management, cable then MPPT allowance.
from math import hypot
for pack,wh,m,eff,aux in [('GW',172.8,.99,.84,.02),('M18',72,.70,.84,.02),('XR',90,.70,.84,.02),('Grin48',1000,5,.80,.05),('Grin36',522,3.15,.80,.05)]:
    for n in range(1,5 if pack[:4]!='Grin' else 4):
        tool=not pack.startswith("Grin")
        stand=24*(.10+n*aux)
        day=5*(2.55*.75+9.8*.25)/eff+stand
        usable=n*wh*.8*.8
        # Ground inference, loads compare only items carried by the spider.
        wet=22.29+(m*n+1.25 if tool else (m+1.35)*n)
        w=wet*9.81
        print(pack,n,'Wh/day, old, new nights, wet kg, static, handling, reaction, extra 2g waist',*[round(v,2) for v in (day,usable/(18.6*5/eff+stand),usable/day,wet,w,2*w,hypot(2*w,734.54),0 if tool else 2*9.81*(wet-22.29))])
print('GW pair max avg W, active fraction',(345.6*.64/7-3.36)*.84/5,((345.6*.64/7-3.36)*.84/5-2.55)/7.25)
for f in [0,.25,.30,.50,1]:
    e=5*(2.55+7.25*f)/.84+3.36
    print('GW pair active',f,'day Wh, nights',round(e,3),round(.64*345.6/e,2))
for option,idle,on,cable,overhead,eta in [
    ('B',8.25,17.6,1.5,6.5,.88),('C',9.75,18.7,.4,0,.88)]:
    print(option,'W',idle,on)
    for duty in [0,.3,1]:
        day=5*((1-duty)*idle+duty*on+cable)/eta+.10*24+overhead
        print('active',duty,'Wh/day, week, nominal needed at 64%',*[round(v,2) for v in (day,7*day,7*day/.64)])
        if option=='B' and duty==.3:
            for sun in (1,.25,.15,0):
                gain=100*2.8*.65*sun
                print('solar factor',sun,'in, net, after 3, after 7 (unclipped)',*[round(v,2) for v in [gain,gain-day,409.6+3*(gain-day),409.6+7*(gain-day)]])
available=345.6*.8*.8
for show,watch,wakes in [(10,0,0),(5,0,0),(5,5,12),(5,5,20),(5,5,30)]:
    showW=4.3625/.84
    watchWh=.04*watch+wakes*(showW/60+.02)
    used=show*showW+watchWh+3.36
    print('Schedule show h, watch h, wakes',show,watch,wakes,'watch extra, daily, weekly, nights',*[round(a,3) for a in [watchWh,used,7*used,available/used]])
    if wakes==12:
        lim=(available/7-3.36-.04*watch-.02*wakes)*.84/(show+wakes/60)
        print('limit W active fraction',lim,(lim-2.55)/7.25,'viewing 10 min, 5h',*[available/(used+.6*t/.84) for t in [1/6,5]])
