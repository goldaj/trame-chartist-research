const gcd=(a,b)=>b?gcd(b,a%b):a;
const rot=(w,k)=>w.map((_,i)=>w[(i-k%w.length+w.length)%w.length]);
const sum=w=>w.reduce((a,b)=>a+b,0);
const sorted=x=>x.slice().sort((a,b)=>a-b);
const assert=b=>{if(!b)throw Error('assert')};
const ZERO=1e-10;
const cache=new Map();
function pattern(n,k){
 const key=n+':'+k;if(cache.has(key))return cache.get(key);
 const p=n/gcd(n,k);
 const base=Array.from({length:n},(_,i)=>Math.floor((i+1)*k/n)-Math.floor(i*k/n));
 const refs=Array.from({length:p},(_,i)=>rot(base,i));
 assert(sum(base)===k && new Set(refs.map(s=>s.join(''))).size===p);
 const val=[p,refs];cache.set(key,val);return val;
}
function get(w,k){
 const [p,refs]=pattern(w.length,k);
 const cost=refs.map(x=>sum(x.map((v,i)=>Number(v!==w[i]))));
 const low=Math.min(...cost);
 const ids=cost.flatMap((v,i)=>v===low?[i]:[]);
 const moments=p===1?[[0,0],[0,0],[0,0]]:[1,2,3].map(j=>[0,1].map(a=>sum(ids.map(r=>(a===0?Math.cos:Math.sin)(2*Math.PI*j*r/p)))/ids.length));
 return {p,low,ids,moments};
}
let seed=20261215;
function rnd(){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296}
function words(n){
 if(n===12)return Array.from({length:1<<n},(_,u)=>Array.from({length:n},(_,i)=>(u>>i)&1));
 const all=[];
 for(let k=0;k<=n;k++)for(let s=0;s<256;s++){
   const w=Array.from({length:n},(_,i)=>Number(i<k));
   for(let j=n-1;j>0;j--){const i=Math.floor(rnd()*(j+1));[w[i],w[j]]=[w[j],w[i]]}
   all.push(w);
 }
 return all;
}
function close(a,b){return Math.hypot(a[0]-b[0],a[1]-b[1])<ZERO}
const out={};
for(const n of [12,24]){
 const ws=words(n);
 const R={words:ws.length, nonzero_first:0, nonzero_any:0, shifts:{}};
 for(const shift of [1,6])R.shifts[shift]={period_alias:0,phase_set_alias_non_period:0,moment1_only_alias:0,moment3_also_alias:0,changed_moment1:0,saved_by_extra:0};
 for(const w of ws){
   const k=sum(w),U=get(w,k);
   R.nonzero_first+=Number(!close(U.moments[0],[0,0]));
   R.nonzero_any+=Number(U.moments.some(x=>!close(x,[0,0])));
   for(const shift of [1,6]){
     const v=rot(w,shift),V=get(v,k), r=R.shifts[shift];
     assert(U.low===V.low && U.p===V.p);
     assert(sorted(U.ids.map(i=>(i+shift)%U.p)).join()===V.ids.join());
     for(let j=1;j<=3;j++){
       const x=U.moments[j-1],th=2*Math.PI*j*shift/U.p;
       const zz=[x[0]*Math.cos(th)-x[1]*Math.sin(th),x[0]*Math.sin(th)+x[1]*Math.cos(th)];
       assert(close(zz,V.moments[j-1]));
     }
     if(shift%U.p===0)r.period_alias++;
     else if(U.ids.join()===V.ids.join())r.phase_set_alias_non_period++;
     else if(close(U.moments[0],V.moments[0])){
       r.moment1_only_alias++;
       if(U.moments.every((x,j)=>close(x,V.moments[j])))r.moment3_also_alias++;
       else r.saved_by_extra++;
     }else r.changed_moment1++;
   }
 }
 for(const v of Object.values(R.shifts))assert(v.period_alias+v.phase_set_alias_non_period+v.moment1_only_alias+v.changed_moment1===R.words);
 out[n]=R;
}
console.log(JSON.stringify(out,null,2));
