const $=id=>document.getElementById(id),canvas=$('yard'),g=canvas.getContext('2d'),fc=$('face').getContext('2d');
let s={cam:'abdomen',noise:2},people=[],clock=0,stopped=false,run=rig(),r,drag=null,nextID=0,chosenID=1,frames=0;
const ground=(x,y,z=0)=>[420+64*x,255+40*y-50*z];
function line(pts,c,w=2,fill=false){
  g.strokeStyle=c;g.fillStyle=c;g.lineWidth=w;g.lineCap='round';g.lineJoin='round';
  g.beginPath();pts.forEach(p=>g.lineTo(...p));if(fill)g.fill();else g.stroke();
}
function oval([x,y],rx,ry,c,w=0){
  g.beginPath();g.ellipse(x,y,rx,ry,0,0,Math.PI*2);
  if(w){g.lineWidth=w;g.strokeStyle=c;g.stroke();}else{g.fillStyle=c;g.fill();}
}
function label(txt,[x,y],c='#dae8f0',n=24){
  g.textAlign='center';g.font='600 '+n+'px system-ui';g.fillStyle=c;g.fillText(txt,x,y);
}
function glow(pt,rad,a){
  let grad=g.createRadialGradient(...pt,0,...pt,rad);grad.addColorStop(0,a);grad.addColorStop(1,'transparent');oval(pt,rad,rad,grad);
}
const bg=document.createElement('canvas');bg.width=840;bg.height=730;
function scenery(){
  let roll=random(481),sky=g.createLinearGradient(0,0,0,730);
  sky.addColorStop(0,'#101928');sky.addColorStop(.31,'#253846');sky.addColorStop(1,'#101f29');
  g.fillStyle=sky;g.fillRect(0,0,840,730);
  for(let j=0;j<90;j++)oval([840*roll(),115*roll()],1.3,1.3,'#8396aa');
  for(let j=0;j<44;j++){
    let x=roll()*840,y=118+45*roll();
    line([[x,y],[x+8*roll(),y-125*roll()]],'#0a1721',8);
    for(let k=0;k<30;k++)oval([x+roll()*100-50,y-90*roll()-30],10+roll()*18,12,'#0d1925');
  }
  for(let i=0;i<840;i+=39)line([[i,148],[i,204]],'#31434c',30);
  for(let y of [146,192])line([[0,y],[840,y]],'#4a5961',5);
  for(let x=18;x<840;x+=65){glow([x,143],32,'#e8a75599');oval([x,143],3.2,4,'#ffe0a6');}
  g.fillStyle='#424954';g.fillRect(0,351,840,108);
  for(let y of [351,459])line([[0,y],[840,y]],'#77776d',3);
  for(let i=10;i<840;i+=117)line([[i,355],[i-16,456]],'#272f39',2);
  for(let i=0;i<1450;i++){let x=roll()*840,y=roll()*516+212;oval([x,y],roll()*3,.9,roll()>.5?'#d6ac6c33':'#07151c44');}
  for(let i=0;i<20;i++){
    let a=i*Math.PI/10,arms=[[420,160],[420+218*cos(a),133+112*sin(a)]];
    line(arms,'#b6bac165',1.5);
    for(let k=1;k<6;k++){
      let v=k/5,ring=[];for(let j=0;j<=8;j++){
        let ang=a+Math.PI*j/80,m=v*(1-.08*sin(Math.PI*j/8));
        ring.push([420+m*218*cos(ang),160+m*(112*sin(ang)-27)]);
      }line(ring,'#f4ecdd70',1.3);
    }
  }
  for(let side of [-1,1]){
    for(let j=0;j<215;j++){
      let x=420+side*(405+roll()*65-36),y=170+roll()*590;
      oval([x,y],9+roll()*17,9+roll()*10,['#1b3736','#283e37','#3d4334','#101f24'][j%4]);
    }
    for(let y of [287,515,662]){
      let x=420+side*365;glow([x,y],54,'#ff9b3877');
      for(let k of [-1,1,0])oval([x+10*k,y],11,16,k?'#b9682b':'#ed9240');
      line([[x,y-13],[x+3,y-21]],'#987340',4);
      for(let k of [-1,1])line([[x+5*k,y-4],[x+10*k,y-6],[x+9*k,y]],'#492816',1,true);
      line([[x-10,y+5],[x,y+10],[x+10,y+5]],'#492816',2);
    }
  }
  bg.getContext('2d').drawImage(canvas,0,0);
}
function field(c){
  // Sweep horizontal bearings. Solve for the first visible patch of ground.
  let near=[],far=[];
  for(let i=-65;i<=65;i++){
    let a=i*rad,lo=0,hi=s.range;
    if(!project(c,c.x+hi*sin(a+c.a*rad),c.y+hi*cos(a+c.a*rad),0).in)continue;
    for(let k=0;k<11;k++){
      let mid=(lo+hi)/2;
      if(project(c,c.x+mid*sin(a+c.a*rad),c.y+mid*cos(a+c.a*rad),0).in)hi=mid;else lo=mid;
    }
    let ray=d=>ground(c.x+d*sin(a+c.a*rad),c.y+d*cos(a+c.a*rad));
    near.push(ray(hi));far.push(ray(s.range));
  }
  if(near.length){
    let ring=near.concat(far.reverse(),near.slice(0,1));
    line(ring,'#2cb2a542',1,true);line(ring,'#58d3c2be',2.7);
    g.setLineDash([7,9]);line([near[0],ground(c.x,c.y,c.h),near.at(-1)],'#9cf2d980',2);g.setLineDash([]);
  }
  for(const d of [2,5,8,10]){
    g.setLineDash([4,10]);line([ground(-4.2,d),ground(4.65,d)],'#a1b8be77',1.6);g.setLineDash([]);
    label(d+' m',ground(-4.72,d+.18),'#dfe6e8',24);
  }
}
function spider(b){
  let pt=(x,y,z,a=b.yaw)=>ground(b.x+x*cos(a*rad)+y*sin(a*rad),y*cos(a*rad)-x*sin(a*rad),1.038+z+b.rise);
  let conv=(p,side)=>pt(side*p[0]/1000,-p[1]/1000,p[2]/1000);
  oval(ground(b.x,0),58,17,'#050a13a3');
  line([[420,-8],pt(0,0,1.46)],'#bfad94',3);
  for(let side of [-1,1])for(let path of MODEL.legs){
    let joint=path.map(p=>conv(p,side));
    line(joint,'#080e18',9);line(joint,'#65646a',5);
    for(let p of joint.slice(1,-1)){oval(p,6,8,'#423d39');oval([p[0]-1,p[1]-2],4,5,'#89796b');}
  }
  for(let side of [-1,1])line(MODEL.palp.map(p=>conv(p,side)),'#998571',4);
  for(let k of [1,0]){
    let a=k?b.ha:b.yaw,path=MODEL.body[k],edge=[];
    for(let side of [-1,1]){
      let half=path.map(([z,x])=>pt(side*x*.001,0,z*.001,0));
      edge.push(...(side>0?half.reverse():half));
    }
    let p=pt(0,0,k?.97:.28),color=g.createRadialGradient(p[0]-5,p[1]-12,0,...p,k?40:25);
    color.addColorStop(0,'#f5b142');color.addColorStop(.52,'#b24b26');color.addColorStop(1,'#330f18');
    line(edge,'#24141b',5);line(edge,color,1,true);
    let seed=random(k+12);
    for(let i=0;i<150;i++){
      let [z,x]=path[1+Math.floor(seed()*(path.length-2))];
      let h=(seed()-.5)*1.4*x;
      oval(pt(h/1000,0,z/1000,0),1+seed()*2,1+seed()*1.5,i%3?'#4f1c1988':'#fbd464aa');
    }
  }
  for(const [x,y,z] of MODEL.eyes){
    const p=pt(x/1000,-y/1000,z/1000);
    oval(p,3.15,3.15,'#f24132');if(!r.blink)oval([p[0]+r.mm*.064,p[1]],1.6,1.6,'#fff4bf');
  }
  const c=b.camera;let dot=ground(c.x,c.y,c.h);
  if(s.cam==='house'){line([ground(c.x,c.y),dot],'#a3aaa7',4);label('House',[dot[0]-53,dot[1]+7],'#e7f6f5',22);}
  oval(dot,5,5,'#0c2330');oval(dot,6,6,'#89ffdf',2.4);
}
function walker(p,bones=false){
  let h=p.h,pt=(x,z)=>ground(p.x+x,p.y,z*h);
  let gold=p.id===r.chosen,skin=bones?'#dbd4c7':'#d99c7f',color=bones?skin:['#db8159','#62b5ea','#9b89d8','#cd82af','#6ac2b7'][p.id%5];
  let stride=p.v?.18*sin(clock*5.4+p.id):.1;
  oval(pt(0,0),24,7,'#090e1b9c');
  if(!bones)oval(pt(0,0),27,10,gold?'#ffdb71':r.observed.includes(p.id)?'#97dacc':'#b8bcc880',gold?4:2);
  for(let sign of [-1,1]){
    line([pt(sign*.06,.47),pt(sign*stride*.58,.26),pt(sign*stride,.035)],bones?skin:'#181e32',bones?4:8);
    line([pt(sign*.15,.76),pt(sign*(.19-stride*.4),.55),pt(sign*.24,.45)],color,bones?3:7);
  }
  if(bones){line([pt(0,.45),pt(0,.88)],skin,3);for(let i=0;i<4;i++)line([pt(-.12,.74-.05*i),pt(.12,.74-.05*i)],skin,2);}
  else line([pt(-.2,.44),pt(-.16,.77),pt(0,.83),pt(.16,.77),pt(.2,.44)],color,1,true);
  oval(pt(0,.91),8,9,skin);
  if(bones)for(let side of [-1,1])oval(pt(side*.055,.93),2,3,'#322d30');
  else{
    oval(pt(0,.98),9,5,'#332835');
    let tag=pt(0,1);tag[1]-=20;oval(tag,15,15,gold?'#ffdb71':'#dbe4eb');
    label(String(p.id),[tag[0],tag[1]+8],'#122531',21);
  }
}
function drawFace(){
  if(!portrait.naturalWidth)return;
  fc.drawImage(portrait,0,0);let k=960/695;
  for(const [x,y,z] of MODEL.eyes){
    let cx=480+x*k,cy=350+(214-z)*k;
    if(r.blink||r.mode==='Idle'){
      fc.fillStyle=r.blink?'#240b09':clock%4<.38?'#b41f1990':'#380f0eed';fc.beginPath();fc.ellipse(cx,cy,40*k,38*k,0,0,Math.PI*2);fc.fill();continue;
    }
    // Equivalent diffused patch for seven points on the measured pitch.
    fc.save();fc.beginPath();fc.ellipse(cx,cy,40*k,37*k,0,0,Math.PI*2);fc.clip();
    const u=cx+r.mm*k;
    let col=fc.createRadialGradient(u,cy,0,u,cy,29*k);
    for(let [v,c] of [[0,'#fffef3'],[.38,'#fff3cf'],[.6,'#ffdfafdd'],[1,'#ff671900']])col.addColorStop(v,c);
    fc.fillStyle=col;fc.fillRect(cx-60,cy-60,120,120);fc.restore();
  }
}
function paint(){
  g.drawImage(bg,0,0);field(r.b.camera);spider(r.b);
  if(s.obstacle)walker({x:0,y:2,h:1.75,id:-1},true);
  for(let p of [...people].sort((a,b)=>a.y-b.y))walker(p);
  drawFace();
  $('lock').textContent=r.mode+(r.chosen?' '+r.chosen:'');
  $('direction').textContent=r.mm<-.1?'Left':r.mm>.1?'Right':'Centre';
  $('pitch').textContent=r.b.camera.p+'° down';
  $('error').textContent=r.error==null?'–':Math.abs(r.error).toFixed(1)+'°';
  $('detail').textContent='Turn '+r.b.yaw.toFixed(1)+'° · Seen '+r.observed.length+' of '+people.length+' · '+(s.delay>.35?'Late frames ignored':s.cam==='house'&&s.lost?'Marker lost':(r.range?r.range.toFixed(1)+' m estimated':'Waiting for a walker'));
}
function select(){
  const sel=$('selected');sel.replaceChildren(...people.map(p=>new Option('#'+p.id,p.id)));sel.value=chosenID;
  for(let i of ['short','remove','selected'])$(i).disabled=!people.length;
  $('add').disabled=people.length>=9;
}
function add(x,y,v,h=1.7){
  if(people.length>=9)return;
  chosenID=++nextID;people.push({x,y,v,h,id:chosenID});select();
}
function settings(){
  for(let [k,unit] of Object.entries({wind:'%',twist:'°',miss:'%',delay:' ms',range:' m'})){
    s[k]=+$(k).value;$((k[0])+'v').value=s[k]+unit;
  }
  s.wind/=100;s.miss/=100;s.delay/=1000;
  s.obstacle=$('obstacle').checked;s.lost=$('lost').checked;
  $('marker').hidden=s.cam!=='house';
  for(let b of document.querySelectorAll('[data-cam]'))b.setAttribute('aria-pressed',s.cam===b.dataset.cam);
}
function rerun(){settings();run=rig();r=run(clock,s,people);paint();}
function start(group=false){
  clock=0;people=[];nextID=0;drag=null;
  if(group){add(-1.7,3.2,.82);add(1.8,3.9,-.85);add(-2.2,4.7,.68,1.12);add(.1,6.3,-.4);}
  else{add(-1.5,3.55,.68);add(2.3,6.6,-.5);}
  chosenID=1;select();rerun();
}
function pause(v){stopped=v;$('pause').textContent=stopped?'Play':'Pause';}
$('reset').onclick=()=>{for(let a of document.querySelectorAll('input')){a.value=a.defaultValue;a.checked=false;}s.cam='abdomen';pause(false);start();};
for(let a of document.querySelectorAll('input'))a.oninput=rerun;
for(let b of document.querySelectorAll('[data-cam]'))b.onclick=()=>{s.cam=b.dataset.cam;rerun();};
$('pause').onclick=()=>pause(!stopped);
$('crowd').onclick=()=>{start(true);pause(false);};
$('add').onclick=()=>{add(-2+.45*(people.length%4),2.7+people.length*.68,.55);paint();};
$('clear').onclick=()=>{people=[];chosenID=nextID=0;select();rerun();};
$('selected').onchange=e=>{chosenID=+e.target.value;};
$('remove').onclick=()=>{people=people.filter(p=>p.id!==chosenID);chosenID=people[0]?.id;select();rerun();};
$('short').onclick=()=>{let p=people.find(p=>p.id===chosenID);if(p)p.h=p.h>1.3?1.12:1.7;paint();};
function near(e){
  const rc=canvas.getBoundingClientRect();return [(e.clientX-rc.left)*840/rc.width,(e.clientY-rc.top)*730/rc.height];
}
canvas.onpointerdown=e=>{
  let [u,v]=near(e),best=52;
  for(const p of people){
    let [x,y]=ground(p.x,p.y),d=Math.hypot(x-u,v-clamp(v,y-50*p.h-24,y));
    if(d<best){best=d;drag={u,v,x:p.x,y:p.y,p,moved:false};}
  }
  if(drag){chosenID=drag.p.id;select();canvas.setPointerCapture(e.pointerId);}
};
canvas.onpointermove=e=>{
  if(!drag)return;
  const [u,v]=near(e),dx=u-drag.u,dy=v-drag.v;
  if(Math.hypot(dx,dy)<6&&!drag.moved)return;
  drag.moved=true;drag.p.v=0;drag.p.x=clamp(drag.x+dx/64,-5.5,5.5);drag.p.y=clamp(drag.y+dy/40,.55,11.2);paint();
};
canvas.onpointerup=()=>{if(drag&&!drag.moved)drag.p.v=drag.p.v?0:.66;drag=null;};
canvas.onpointercancel=()=>drag=null;
canvas.onkeydown=e=>{
  if(e.key===' '){pause(!stopped);e.preventDefault();return;}
  let p=people.find(p=>p.id===chosenID);
  if(!p||!e.key.startsWith('Arrow'))return;e.preventDefault();
  p.v=0;p.x=clamp(p.x+.2*((e.key==='ArrowRight')-(e.key==='ArrowLeft')),-5.5,5.5);
  p.y=clamp(p.y+.2*((e.key==='ArrowDown')-(e.key==='ArrowUp')),.55,11.2);paint();
};
document.querySelector('.face').onclick=()=>document.body.classList.toggle('big');
function tick(){
  clock+=1/60;
  for(let p of people){if(drag?.p===p)continue;p.x+=p.v/60;if(p.x*p.v>0&&Math.abs(p.x)>Math.min(4.85,1.1+.37*p.y))p.v*=-1;}
  r=run(clock,s,people);
}
let prev=0,remain=0,lastPaint=0;
function frame(t){
  if(!stopped){
    remain+=Math.min(.1,(t-prev)/1000);
    while(remain>=1/60){tick();remain-=1/60;}
    if(t-lastPaint>=30){paint();frames++;lastPaint=t;}
  }
  prev=t;requestAnimationFrame(frame);
}
scenery();start();portrait.onload=drawFace;requestAnimationFrame(frame);
