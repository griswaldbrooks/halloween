const rad=Math.PI/180, sin=Math.sin,cos=Math.cos, clamp=(x,a,b)=>Math.min(b,Math.max(a,x));
function random(seed){return ()=>((seed=(1664525*seed+1013904223)>>>0)/4294967296);}
function pose(t,s){
  let x=s.wind*.20*sin(2*Math.PI*t/3.5), yaw=s.wind*15*sin(2*Math.PI*t/6);
  const rise=3-Math.sqrt(9-x*x), ha=yaw+s.twist;
  const cam=(h,f,a,p)=>({x:x+f*sin(a*rad),y:f*cos(a*rad),h:h+rise,a,p});
  const camera=s.cam==='house'?{x:-3,y:-2,h:3.2,a:33,p:24}:
    s.cam==='brow'?cam(1.408,.288,yaw,6):cam(1.898,.48,ha,16);
  return {x,yaw,ha,rise,camera,eye:cam(1.278,.285,yaw,0)};
}
function project(c,x,y,z){
  const dx=x-c.x,dy=y-c.y,h=c.h-z;
  let u=dx*cos(c.a*rad)-dy*sin(c.a*rad),v=dy*cos(c.a*rad)+dx*sin(c.a*rad);
  let depth=v*cos(c.p*rad)+h*sin(c.p*rad);
  let rx=u/depth/Math.tan(33*rad),ry=(h*cos(c.p*rad)-v*sin(c.p*rad))/depth/Math.tan(20.5*rad);
  return {rx,ry,depth,in:depth>0&&Math.abs(rx)<=1&&Math.abs(ry)<=1,
          dist:Math.hypot(dx,dy),angle:Math.atan2(u,v)/rad};
}
function visible(c,p,others,standee){
  let blockers=standee?[...others,{x:0,y:2,h:1.75,w:.42}]:others;
  let seen=0;
  for(let fraction of [.46,.62,.78,.94]){
    let z=fraction*p.h;
    if(!project(c,p.x,p.y,z).in)continue;
    let dx=p.x-c.x,dy=p.y-c.y;
    let hidden=blockers.some(q=>{
      if(q===p)return false;
      let t=((q.x-c.x)*dx+(q.y-c.y)*dy)/(dx*dx+dy*dy);
      return t>0&&t<.99 && c.h+t*(z-c.h)<=q.h &&
        Math.hypot(q.x-c.x-t*dx,q.y-c.y-t*dy)<(q.w||.44)/2;
    });
    if(!hidden)seen++;
  }
  return seen;
}
function exposure(t,s,people,rng){
  const b=pose(t,s),c=b.camera,boxes=[],ids=[],seen=[];
  const marker=s.cam!=='house'||(!s.lost && project(c,b.x,0,1.52).in);
  for(const p of people){
    let v=visible(c,p,people,s.obstacle),f=project(c,p.x,p.y,p.h*.68);
    if(!v||f.dist>s.range||!marker)continue;
    seen.push(p.id);
    const miss=s.miss*(1+Math.max(0,f.dist-5)/5)+.08*(4-v);
    if(rng()<miss)continue;
    // Invert the calibrated pixel ray. Nominal width gives noisy depth.
    // A house view instead needs a visible foot and a current pose marker.
    let angle,range;
    if(s.cam==='house'){
      if(!project(c,p.x,p.y,0).in)continue;
      angle=project(b.eye,p.x,p.y,0).angle;
      range=Math.hypot(p.x-b.x,p.y);
    }else{
      let a=f.angle*rad,d=f.dist*(1+(rng()-.5)*.08);
      let forward=d*cos(a)+(s.cam==='abdomen'?.48:.288);
      angle=Math.atan2(d*sin(a),forward-.285)/rad;
      range=Math.hypot(d*sin(a),forward);
    }
    angle+=(rng()-.5)*s.noise*(s.cam==='house'?2:1);
    boxes.push({angle,range});ids.push(p.id);
  }
  return {time:t,boxes,ids,seen};
}
function rig(seed=312){
  const run=tracker(),rng=random(seed),queue=[];
  let n=0,chosen=null,observed=[],inView=[],frame=-1;
  return function advance(time,s,people){
    if(time+1e-6>=n/10){queue.push(exposure(time,s,people,rng));n=Math.floor(10*time+.0001)+1;}
    let packet;
    while(queue.length && queue[0].time+s.delay<=time+.00001)packet=queue.shift();
    let result=run(time,packet);
    if(packet){
      inView=packet.seen;observed=packet.ids;frame=packet.time;
      if(result.winner>=0)chosen=observed[result.winner];
    }
    if(!result.range)chosen=null;
    const b=pose(time,s),p=people.find(p=>p.id===chosen);
    const angle=p?project(b.eye,p.x,p.y,1).angle:0;
    return {...result,chosen,inView,observed,b,frame,truth:angle,error:p?result.angle-angle:null};
  };
}
