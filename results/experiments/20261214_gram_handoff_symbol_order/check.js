const a=[-2,-1,0,1,2], n=6, H=new Map(), W=new Map(), tab=[0,0,0,0];
let total=0;
function emits(x, cum) {
 let k=0,last=0,sw=0;
 for(const p of x){
  k=cum?k+p:p;
  const s=Math.sign(k);
  if(!s)continue;
  if(last&&s!==last&&++sw===2)return true;
  last=s;
 }
 return false;
}
for(let j=0;j<a.length**n;j++){
 let q=j;const x=[],cnt=[0,0,0,0,0];
 for(let i=0;i<n;i++){const k=q%5;q=Math.floor(q/5);x.push(a[k]);cnt[k]++}
 const Y=Number(emits(x,true)), Z=Number(emits(x,false));
 const key=cnt.join('-');
 const wk=[x.filter(v=>v!==0).length,Math.sign(x.reduce((s,v)=>s+v,0)),Math.sign(x[0]),Math.sign(x.at(-1))].join(':');
 if(!W.has(wk))W.set(wk,new Set());W.get(wk).add(Y);
 if(!H.has(key))H.set(key,[0,0,0]);
 const h=H.get(key);h[0]++;h[1]+=Y;h[2]+=Z;
 tab[Y*2+Z]++;total++;
}
const out={total,histograms:H.size,weak:[W.size,[...W.values()].filter(z=>z.size>1).length],cross:tab,states:{}};
for(const [name,col] of [['cumulative',1],['local',2]]){
 const k=[0,0,0], nSeq=[0,0,0];
 for(const v of H.values()){
  const i=v[col]===0?0:v[col]===v[0]?2:1;
  k[i]++;nSeq[i]+=v[0];
 }
 out.states[name]={bins:k,sequences:nSeq};
}
console.log(JSON.stringify(out));
