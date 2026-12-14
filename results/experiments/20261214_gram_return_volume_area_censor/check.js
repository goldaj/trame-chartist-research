const letters=[[-1,-1],[-1,0],[-1,1],[1,-1],[1,0],[1,1]];
const abs=Math.abs,sg=Math.sign;
function pair(w,rot=false){
 const r=w.map(x=>x[0]);let v=w.map(x=>x[1]);if(rot)v=[v.at(-1),...v.slice(0,-1)];
 const s=v.reduce((t,x)=>t+x,0),u=v.map(x=>w.length*x-s);let area=0,net=0,weight=0;
 for(let i=0;i<r.length;i++){
  net+=r[i]*u[i];weight+=abs(u[i]);
  for(let j=i+1;j<r.length;j++)area+=r[i]*u[j]-u[i]*r[j];
 }
 return {area,den:weight*w.length,net};
}
function parse(w){
 for(let f=3;f<=w.length;f++){
  const p=w.slice(0,f),v=pair(p);
  if(v.den&&20*abs(v.area)>=7*v.den){
   return{f,sign:sg(v.area),instant:sg(v.net),rot:sg(pair(p,true).area)};
  }
 }
 return null;
}
const stats={n:0,emits:0,early:0,reversedEmits:0,differentReverseFront:0,asymSupport:0,
 fullNoTriggerAfterEmit:0,fullOpposite:0,fullZero:0,earlyNoFull:0,earlyOpposite:0,oppInstant:0,oppRotation:0};
const examples={};
function run(w){
 if(w.length<6){for(const x of letters)run([...w,x]);return;}
 stats.n++;const rev=[...w].reverse(),orig=pair(w),ret=pair(rev);
 if(orig.area!==-ret.area||orig.den!==ret.den)throw Error('reversal');
 const s=parse(w),q=parse(rev);
 stats.reversedEmits+=+!!q;stats.asymSupport+=+(!!s!==!!q);
 if(!s)return;
 stats.emits++;stats.early+=+(s.f<6);
 stats.differentReverseFront+=+(!!q&&s.f!==q.f);
 const noFull=!orig.den||20*abs(orig.area)<7*orig.den,opp=sg(orig.area)*s.sign<0;
 stats.fullNoTriggerAfterEmit+=+noFull;stats.fullOpposite+=+opp;stats.fullZero+=+(orig.area===0);
 stats.earlyNoFull+=+(s.f<6&&noFull);stats.earlyOpposite+=+(s.f<6&&opp);stats.oppInstant+=+(s.sign*s.instant<0);stats.oppRotation+=+(s.sign*s.rot<0);
 if(opp)examples.relabel??={w,token:s,last:orig};
 if(JSON.stringify(s)!==JSON.stringify(parse(w.slice(0,s.f))))throw Error('not prefix');
}
run([]);console.log(JSON.stringify({stats,examples},null,2));