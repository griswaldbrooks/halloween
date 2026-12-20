/* Portable show loop. Seconds, metres, degrees to the viewer's right.
   Boxes are anonymous {angle, range}. No person identifier enters the rule.
   Feed capture times on the same monotonic clock as now. */
function tracker() {
  let lock=null, candidate=null, gone=0, blinkAt=-20, near=false, direction=0;
  let output=0, filtered=0, lostFrom=0, last=-1, previous=-1, lastPacket=-1;
  const delta=(a,b)=>Math.hypot((a.angle-b.angle)/9,(a.range-b.range)/.9);
  const priority=b=>Math.abs(b.angle)+(b.range>5 ? 40:0);
  return function step(now,packet){
    let winner=-1;
    if(packet && packet.time>lastPacket && now-packet.time<=.35 && packet.time<=now){
      lastPacket=packet.time;
      const boxes=packet.boxes;
      if(lock && !near && boxes.some(b=>b.range<=5)){lock=candidate=null;previous=-1;}
      if(lock){
        let best=1.35;
        boxes.forEach((b,i)=>{let d=delta(b,lock);if(d<best){winner=i;best=d;}});
      }else{
        let best=Infinity;
        boxes.forEach((b,i)=>{let d=priority(b);if(d<best){winner=i;best=d;}});
        const pick=boxes[winner];
        if(!pick || !candidate || delta(pick,candidate)>1 || now-previous>.22) winner=-1;
        candidate=pick;previous=now;
      }
      if(winner!==-1){
        const b=boxes[winner];
        if(!lock){blinkAt=now;filtered=b.angle;}
        const dt=now-last;last=now;lock=b;gone=0;
        near=b.range<=(near?5.4:5);
        filtered+=(b.angle-filtered)*(1-Math.exp(-dt/.15));
        const a=Math.abs(filtered);
        direction=a<5 || (a<7 && Math.sign(filtered)!==direction)?0:Math.sign(filtered);
        output=near ? direction*Math.min(20,20*(a-5)/17) : 0;
        lostFrom=output;
      }
    }
    if(lock && (now-last>.7 || now-lastPacket>.35)){
      lock=candidate=null;gone=now;near=false;direction=0;
    }
    if(!lock) output=lostFrom*Math.max(0,1-(now-gone));
    let mode=lock?(now-last>.11?'Hold':near?'Follow':'Wake'):Math.abs(output)>.01?'Return':'Idle';
    return {mode,winner,mm:output,angle:filtered,blink:now-blinkAt>.10&&now-blinkAt<.31,
      age:lock?now-last:Infinity,range:lock?.range};
  };
}
