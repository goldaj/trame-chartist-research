// Run with Node.js. Deterministic fixtures, all phase offsets.
const out={};
function run(){
 for(const k of [1,2,4,8,16]){
  const modes=['events','calendar','both','base','always'];
  const rows={};
  for(const order of [1,-1]){
   const R=Object.fromEntries(modes.map(m=>[m,{adv:0,harm:0,after:0,oldest:null}]));
   for(let phi=0;phi<k;phi++){
    const events=[];
    for(let d=0;d<240;d++){
     if((d-phi)%k!==0)continue;
     const done=events.filter(x=>x[0]<=d-2), result=order*(d<120?1:-1), recent=done.slice(-8);
     const age=recent.length===8?d-recent[0][0]:null;
     const cw=done.filter(x=>d-x[0]<=60);
     const ok=z=>z.length>=8&&z.reduce((t,y)=>t+y[1],0)>0;
     const decisions={events:ok(recent),calendar:ok(cw),both:ok(recent)&&age<=60,base:false,always:true};
     for(const m of modes){
      if(!decisions[m])continue;
      const r=R[m];
      if(result>0)r.adv++;else r.harm++;
      if(d>=120)r.after++;
      const h=m==='calendar'?d-cw[0][0]:!['base','always'].includes(m)?age:null;
      if(h!==null)r.oldest=Math.max(r.oldest||0,h);
     }
     events.push([d,result]);
    }
   }
   rows[order===1?'good_then_bad':'bad_then_good']=R;
  }
  out[k]=rows;
 }
 return out;
}console.log(JSON.stringify(run(),null,2));
