function partitions(w){
const s=[0];for(let z of w)s.push(s.at(-1)+Number(z)-1);
const loss=(i,j)=>2520*Math.abs(s[j]-s[i])/(j-i);
const out=[];
for(let i=2;i<=w.length-4;i++)for(let j=i+2;j<=w.length-2;j++){
 const a=[loss(0,i),loss(i,j),loss(j,w.length)];
 out.push({cut:[i,j],total:a.reduce((x,y)=>x+y),max:Math.max(...a)});
}
const L=Math.min(...out.map(x=>x.total)),M=Math.min(...out.map(x=>x.max));
const allA=out.filter(x=>x.total===L),allB=out.filter(x=>x.max===M);
return {conflict:!allA.some(x=>x.max===M),L,M,allA,allB,out};
}
function scan(w){
 for(let n=6;n<=w.length;n++){
  let p=w.slice(0,n),r=partitions(p);
  if(r.conflict)return {n,p,r};
 }
 return null;
}
function audit(){
const counts={closed:0,bridgeAtClose:0,bridgeLater:0},rows={},seen={},examples={};
for(let i=0;i<19683;i++){
 const w=i.toString(3).padStart(9,'0'),f=scan(w);
 if(!f)continue;
 counts.closed++;
 let at=0;
 for(let n=f.n;n<=9;n++){
  const p=w.slice(0,n),r=partitions(p);
  if(!r.conflict)continue;
  const u=Math.min(...r.allA.map(x=>x.max)),v=Math.min(...r.allB.map(x=>x.total));
  const b=r.out.filter(x=>x.max<u&&x.total<v);
  if(n===f.n){
   const key=JSON.stringify([n,[...p].sort().join(''),r.L,r.M]);
   const old=seen[key];
   if(old&&old.bridge!==!!b.length)examples.sameOptima??=[old,{p,r,bridge:!!b.length}];
   seen[key]={p,r,bridge:!!b.length};
  }
  if(b.length){
   at=n;examples.bridge??={p,u,v,b:b[0]};break;
  }
 }
 counts.bridgeAtClose+=+(at===f.n);
 counts.bridgeLater+=+(at>f.n);
 const row=rows[f.n]??=[0,0,0];row[0]++;row[1]+=+(at===f.n);row[2]+=+(at>f.n);
}
if(counts.closed!==9300)throw Error('wrong base');
if(examples.sameOptima)examples.sameOptima=examples.sameOptima.map(x=>({p:x.p,L:x.r.L,M:x.r.M,bridge:x.bridge}));
return {counts,rows,examples};
}

console.log(JSON.stringify(audit(),null,2));
