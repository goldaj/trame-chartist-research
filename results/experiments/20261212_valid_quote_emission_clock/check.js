const q=[];for(let b=0;b<=2;b++)for(let a=b;a<=2;a++)q.push([b,a]);
function emit(path,key,retro=false){
  if(!path.length)return [];
  let [,l,h]=path[0], out=[];
  for(let j=1;j<path.length;j++){
    const [_,b,a]=path[j];
    if(b>h||a<l){out.push([path[retro?j-1:j][key],b>h?1:-1]);l=b;h=a}
    else {l=Math.max(l,b);h=Math.min(h,a)}
  }
  return out;
}
const stats={comparisons:0,receptionReplay:0,backdated:0,backdatedLast:0,eventClock:0,eventClockLast:0};
let witness;
const equal=(a,b)=>a.join()===b.join();
for(const a of q)for(const b of q)for(const c of q)for(const d of q)
for(let r=0;r<81;r++){
  const ev=[a,b,c,d].map(([l,h],i)=>[i,l,h,i+Math.floor(r/(3**i))%3]);
  const receive=ev.slice().sort((x,y)=>x[3]-y[3]||x[0]-y[0]);
  const all=emit(receive,3),retro=emit(receive,3,true), exchange=emit(ev,0);
  for(let t=1;t<=5;t++){
    const visible=x=>x.filter(([stamp])=>stamp<t).map(([,s])=>s);
    const ref=emit(receive.filter(z=>z[3]<t),3).map(([,s])=>s);
    stats.comparisons++;
    if(!equal(visible(all),ref))throw Error('causal replay diverges');
    stats.receptionReplay++;
    for(const [k,v] of [['backdated',retro],['eventClock',exchange]]){
      const s=visible(v);stats[k]+=!equal(ref,s);
      stats[k+'Last']+=(ref.at(-1)!==s.at(-1));
    }
    if(!witness&&ref.at(-1)!==visible(retro).at(-1)&&ref.at(-1)!==visible(exchange).at(-1))
      witness={ev,t,ref,retro:visible(retro),exchange:visible(exchange)};
  }
}
console.log(JSON.stringify({stats,witness},null,2));