const q=[];for(let b=0;b<=3;b++)for(let a=b;a<=3;a++)q.push([b,a]);
function encode(p){
  let pending=null,out=[],hist=Array(9).fill(0);
  for(let i=1;i<p.length;i++){
    const [b,a]=p[i].map((x,j)=>Math.sign(x-p[i-1][j]));
    hist[(b+1)*3+a+1]++;
    if(pending&&i-pending.i>2)pending=null;
    if(a&&b){pending=null;continue}
    if(!a&&!b)continue;
    const side=b?'bid':'ask',s=b||a;
    if(pending&&pending.side!==side){
      out.push({visible:i,opened:pending.i,same:s===pending.s,sign:s});
      pending=null;
    }else pending={i,side,s};
  }
  return {out,hist};
}
const stats={paths:0,prefixes:0,withEvent:0,catchup:0,discordant:0,withExtraIdle:0};const sig=new Map();let witness;
for(const a of q)for(const b of q)for(const c of q)for(const d of q){
  const p=[a,b,c,d],{out,hist}=encode(p);
  stats.paths++;stats.withEvent+=+(out.length>0);
  stats.catchup+=out.filter(e=>e.same).length;stats.discordant+=out.filter(e=>!e.same).length;
  stats.withExtraIdle+=out.filter(e=>e.visible-e.opened===2).length;
  for(let k=1;k<=4;k++){
    if(JSON.stringify(encode(p.slice(0,k)).out)!==JSON.stringify(out.filter(e=>e.visible<k)))throw Error('lookahead');
    stats.prefixes++;
  }
  if(out.some(e=>e.opened>=e.visible))throw Error('backdating');
  const h=hist.join();const prior=sig.get(h);
  if(!witness&&prior&&Boolean(prior.out.length)!==Boolean(out.length))witness={pathA:prior,pathB:{p,out},commonHistogram:hist};
  if(!prior)sig.set(h,{p,out,returns:new Set(),n:0});
  const v=sig.get(h);v.n++;v.returns.add(out.map(e=>e.same?'catchup':'different').join());
}
const vals=[...sig.values()];
console.log(JSON.stringify({stats,histograms:vals.length,ambiguous:vals.filter(v=>v.returns.size>1).length,
  pathsWithAmbiguousHistogram:vals.filter(v=>v.returns.size>1).reduce((a,v)=>a+v.n,0),witness},null,2));