const fs=require('node:fs'),path=require('node:path'),assert=require('node:assert/strict');
const load=f=>fs.readFileSync(path.join(__dirname,f),'utf8');
const code=load('tracker.js')+'\n'+load('yard.js');
const {tracker,pose,visible,rig,exposure}=Function(code+';return {tracker,pose,visible,rig,exposure}')();
for(let name of ['tracker','yard','walk-ui'])assert(load('../simulation.html').includes(load(name+'.js')));
let track=tracker();
const hit=(t,...bearings)=>track(t,{time:t,boxes:bearings.map(a=>({angle:a,range:3}))});
assert.equal(hit(0,-15,10).mode,'Idle');
assert.equal(hit(.1,-15,10).winner,1);
assert.equal(hit(.2,0,11).winner,1);
assert.equal(hit(.3).winner,-1);
for(let i=4;i<9;i++)assert.equal(hit(i/10).mode,'Hold');
assert.equal(hit(1).mode,'Return');assert.equal(hit(2.1).mm,0);
assert.equal(hit(2.2,30).mode,'Idle');assert.equal(hit(2.3,30).mm,20);
assert.equal(track(2.71,{time:2.3,boxes:[]}).mode,'Return');
track=tracker();
assert.equal(hit(0,6).mm,0);assert.equal(hit(.1,6).mm,0);
assert(hit(.2,18).mm>0);
track=tracker();
let duo=t=>track(t,{time:t,boxes:[{angle:2,range:8},...(t>.1?[{angle:17,range:3}]:[])]});
duo(0);assert.equal(duo(.1).mode,'Wake');duo(.2);assert.equal(duo(.3).mode,'Follow');
let settings={wind:0,miss:0,range:10,obstacle:false,noise:0,delay:.15,twist:0,cam:'abdomen'};
let option=(cam,o={})=>({...settings,cam,...o});
const actor=(x,y,h=1.7,id=1)=>({id,x,y,h});
for(const cam of ['brow','abdomen','house']){
  const s=option(cam),b=pose(0,s);
  console.log(cam,'visible quarters child 1.25 m, adult 5 m behind skeleton, adult 10 m behind skeleton',
     [visible(b.camera,actor(0,1.25,1.12),[],false),...[5,10].map(d=>visible(b.camera,actor(0,d),[],true))]);
  if(cam==='house'){s.lost=true;assert.equal(exposure(0,s,[actor(0,4)],()=>.9).boxes.length,0);}
  for(let [wind,twist,delay,miss] of [[0,0,.15,0],[1,0,.15,.1],[1,0,.30,.1],[1,5,.15,.1],[1,10,.15,.1],[1,0,.4,.1]]){
    Object.assign(s,{wind,twist,delay,miss,lost:false,noise:miss?2:0});
    let run=rig(),errs=[],valid=0;
    for(let i=0;i<60*61;i++){
      let r=run(i/60,s,[actor(0,4)]);
      if(i>=60&&r.error!=null){errs.push(Math.abs(r.error));if(r.mode==='Follow')valid++;}
    }
    errs.sort((a,b)=>a-b);
    const p95=errs[Math.floor(errs.length*.95)]||0;
    if(!wind)assert(p95<.001);
    if(delay>.35)assert(!errs.length);
    console.log(cam,wind,twist,delay,miss,'track % incl hold, follow %, p95 and max deg',
    ...[errs.length/36,valid/36,p95,Math.max(0,...errs)].map(x=>x.toFixed(2)));
  }
}
for(let cam of ['brow','abdomen','house']){
 let s=option(cam,{wind:.5,miss:.1,noise:2}),run=rig(),last=0,alt=0,flips=0,naive=0,hits=0;
 for(let i=0;i<600;i++){
   let x=1.7*Math.sin((i/60-2)*1.4);
   let people=[actor(x,3.2),actor(-x*.86+.3,4.3,1.7,2)];
   let r=run(i/60,s,people);
   if(r.chosen){if(last&&last!==r.chosen)flips++;last=r.chosen;hits++;}
   if(i%6===0){
     let seen=people.filter(p=>r.observed.includes(p.id));
     let nearest=seen.sort((p,q)=>Math.abs(p.x/p.y)-Math.abs(q.x/q.y))[0]?.id;
     if(nearest){if(alt&&nearest!==alt)naive++;alt=nearest;}
   }
 }
 console.log(cam,'10s crossing, lock switches / raw centre switches / tracked %',flips,naive,(hits/6).toFixed(1));
}
console.log('PASS. Embedded source, acquisition, persistence, hold, release, hysteresis, travel, marker, stale data, static aim.');
