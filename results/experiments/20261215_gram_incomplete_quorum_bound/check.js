function experiment(){
const bits=Array.from({length:16},(_,i)=>Array.from({length:4},(_,j)=>(i>>j)&1));
const out={calendars:0,thirdVoiceChecks:0,nonUnique:0,fullWidth:0,histAmbiguousOrigins:[0,0,0,0,0],maxPossibleWidth:0, example:null};
for(const y of bits.slice(1,-1)){
 const n1=y.reduce((a,x)=>a+x,0),n0=4-n1;
 const w=y.map(x=>x?n0:n1),den=2*n0*n1;
 for(const b of bits)for(const a of bits)for(const c of bits){
   const f=b.map((v,i)=>a[i]!==v&&c[i]!==v?1-v:v);
   const AM=a.map((v,i)=>v!==c[i]);let stable=0,gain=0,loss=0;
   for(let j=0;j<4;j++){if(f[j]===y[j])stable+=w[j];if(AM[j]){if(f[j]===y[j])loss+=w[j];else gain+=w[j];}}
   let lo=Infinity,hi=-Infinity;
   for(const z of bits){let s=0;for(let i=0;i<4;i++){const agree=(a[i]!==b[i])+(c[i]!==b[i])+(z[i]!==b[i]);const d=agree>=2?1-b[i]:b[i];if(d===y[i])s+=w[i];}lo=Math.min(lo,s);hi=Math.max(hi,s);out.thirdVoiceChecks++;}
   if(lo!==stable-loss||hi!==stable+gain)throw Error("non-sharp bound");
   const q=AM.filter(Boolean).length;
   out.calendars++;out.histAmbiguousOrigins[q]++;out.nonUnique+=+(hi!==lo);out.fullWidth+=+(hi-lo===den);
   const delta=(hi-lo)/den;
   if(delta>out.maxPossibleWidth){out.maxPossibleWidth=delta;out.example={y,b,a,c,lo:lo/den,hi:hi/den,default:stable/den};}
 }
}
return out;
}
console.log(JSON.stringify(experiment(), null, 2));
