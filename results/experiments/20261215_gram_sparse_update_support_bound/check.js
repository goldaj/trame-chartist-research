function experiment(){
const n=6,S=1<<n,bits=Array.from({length:S},(_,i)=>Array.from({length:n},(_,j)=>(i>>j)&1));
const out={setups:0,assignments:0,emptyGain:0,fullBlindTight:0,maxAdvantageOverNaiveAccuracy:0};
for(let j=1;j<S-1;j++){
 const y=bits[j],p=y.reduce((a,x)=>a+x,0),m=n-p,w=y.map(v=>v?m:p),den=2*p*m;
 for(let b=0;b<S;b++){
  const z=bits[b],hit=z.map((v,i)=>v===y[i]);
  for(let A=0;A<S;A++){
   const mask=bits[A],active=mask.reduce((s,v)=>s+v,0);
   const upper=mask.reduce((s,v,i)=>s+(v&&!hit[i]?w[i]:0),0);
   const lower=-mask.reduce((s,v,i)=>s+(v&&hit[i]?w[i]:0),0);
   const minority=Math.min(p,m);
   const cap=Math.min(active,minority)*Math.max(p,m)+Math.max(0,active-minority)*minority;
   let lo=Infinity,hi=-Infinity;
   for(let f=A;;f=(f-1)&A){
    const zz=bits[f];const d=zz.reduce((s,v,i)=>s+(v?(hit[i]?-w[i]:w[i]):0),0);
    lo=Math.min(lo,d);hi=Math.max(hi,d);out.assignments++;
    if(f===0)break;
   }
   if(lo!==lower||hi!==upper||hi>cap)throw Error("exact support");
   out.setups++;out.emptyGain+=+(active>0&&hi===0);out.fullBlindTight+=+(hi===cap);
   out.maxAdvantageOverNaiveAccuracy=Math.max(out.maxAdvantageOverNaiveAccuracy,hi/den-active/n);
  }
 }
}
return out;
}
console.log(JSON.stringify(experiment(), null, 2));
