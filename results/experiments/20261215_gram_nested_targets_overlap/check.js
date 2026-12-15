const run=()=>{
let state=20261215;function rnd(){state^=state<<13;state^=state>>>17;state^=state<<5;return (state>>>0)/4294967296;}
const out={gliding:{},daily:{}};
for(const m of Object.values(out))Object.assign(m,{n:1200,sum:0,sum2:0,wilson:0,week:0,naive_width:0,week_width:0});
for(let i=0;i<1200;i++){
 const path=[0];for(let j=0;j<84*24+23;j++)path.push(path.at(-1)+(rnd()<.5?1:-1));
 const q=Array.from({length:84*24},(_,j)=>{const s=path[j+24]-path[j];return s===0?Number(rnd()<.5):Number(s>0);});
 for(const [k,delta] of [['gliding',1],['daily',24]]){
  const y=k==='daily'?q.filter((_,j)=>j%24===0):q;
  const n=y.length,P=y.reduce((a,b)=>a+b,0)/n,Z=1.959963984540054;
  const wc=(P+Z*Z/(2*n))/(1+Z*Z/n), wd=Z*Math.sqrt(P*(1-P)/n+Z*Z/(4*n*n))/(1+Z*Z/n);
  const a=168/delta;
  const D=Array.from({length:12},(_,b)=>y.slice(b*a,(b+1)*a).reduce((c,v)=>c+v,0)/a);
  const cd=2.201*Math.sqrt(D.reduce((s,p)=>s+(p-P)**2,0)/(11*12));
  const m=out[k];m.sum+=P;m.sum2+=P*P;m.wilson+=Math.abs(wc-.5)<=wd;m.week+=Math.abs(P-.5)<=cd;m.naive_width+=2*wd;m.week_width+=2*cd;
 }
}
for(const m of Object.values(out))m.variance=(m.sum2-m.sum*m.sum/m.n)/(m.n-1);
return out;
};
console.log(JSON.stringify(run(),null,2));
