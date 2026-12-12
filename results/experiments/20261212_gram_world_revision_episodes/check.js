const opts=[null,0,1];
const choices=opts.flatMap(a=>opts.map(b=>[a,b]));
const first=choices.filter(x=>x.every(v=>v!==null));
function dense(path){
  let x=[null,null], dates=[-1,-1];
  return path.map((row,t)=>row.map((v,j)=>{
    if(v!==null){x[j]=v;dates[j]=t}
    return [x[j],dates[j],t-dates[j],+(v!==null)];
  }));
}
function sparse(path,valueOnly){
  let last=[null,null],out=[];
  for(let t=0;t<path.length;t++)for(let j=0;j<2;j++){
    const v=path[t][j];if(v===null)continue;
    if(!valueOnly||last[j]!==v)out.push([t,j,v]);
    last[j]=v;
  }
  return out;
}
function decode(events,n){
  const cell=Array.from({length:n},()=>[null,null]);
  for(const [t,j,v] of events){if(t<n)cell[t][j]=v}
  return dense(cell);
}
const stats={paths:0,prefixes:0,denseAssetFields:0,episodes:0,valueEpisodes:0,unreconstructableByValue:0,differentValue:0,differentProvenance:0};
let witness;
for(const a of first)for(const b of choices)for(const c of choices)for(const d of choices){
  const p=[a,b,c,d], full=dense(p), table=sparse(p,false), control=sparse(p,true), weaker=decode(control,4);
  stats.paths++;
  stats.denseAssetFields+=8;stats.episodes+=table.length;stats.valueEpisodes+=control.length;
  let bad=0;
  for(let t=0;t<4;t++)for(let j=0;j<2;j++){
    stats.differentValue+=+(full[t][j][0]!==weaker[t][j][0]);
    const q=JSON.stringify(full[t][j])!==JSON.stringify(weaker[t][j]);stats.differentProvenance+=+q;bad+=q;
  }
  stats.unreconstructableByValue+=+(bad>0);
  if(!witness&&bad)witness={p,table,control};
  for(let k=1;k<=4;k++){
    const enc=table.filter(([t])=>t<k);
    if(JSON.stringify(enc)!==JSON.stringify(sparse(p.slice(0,k),false)))throw Error('suffix modifies encoding');
    if(JSON.stringify(decode(enc,k))!==JSON.stringify(full.slice(0,k)))throw Error('failure to reconstruct');
    stats.prefixes++;
  }
}
console.log(JSON.stringify({stats,witness},null,2));