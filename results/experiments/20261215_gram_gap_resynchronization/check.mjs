const CAP=4, ERASE=4, N=12;
function init(){return {buf:[],raw:[]}}
function step(q,i,v,k){
 const old=q.buf.slice(),tail=q.raw;
 const delim=(k==='marker010'&&tail.length===2&&tail[0]===0&&tail[1]===1&&v===0);
 let buf=old;
 if(k==='run'&&old.length&&old[0]!==v)buf=[];
 buf.push(v);
 if(buf.length===CAP||delim||(k==='global'&&(i+1)%CAP===0))buf=[];
 return {buf,raw:k==='marker010'?[...tail,v].slice(-2):[]};
}
function same(a,b){
 return a.buf.join()===b.buf.join()&&a.raw.join()===b.raw.join();
}
const assert=b=>{if(!b)throw Error('assert')};
function trace(w,k){
 let a=init(), b=init(), result=[];
 for(let i=0;i<w.length;i++){
   a=step(a,i,w[i],k);
   if(i<=ERASE)continue;
   b=step(b,i,w[i],k);
   result.push(same(a,b));
 }
 for(let i=1;i<result.length;i++)assert(!result[i-1]||result[i]);
 return result;
}
assert(trace(Array(N).fill(1),'local').every(v=>!v));
const toy=[0,0,1,1,1,0,1,0,1,1,0,0];
assert(trace(toy,'marker010')[2]);
const out={};
for(const k of ['local','global','run','marker010']){
 const by=new Array(N-ERASE-1).fill(0);
 let sum=0,n0=0,n1=0,c1=0,constant=0;
 for(let i=0;i<(1<<N);i++){
   const w=Array.from({length:N},(_,j)=>(i>>j)&1);
   const C=w.slice(ERASE+1).every(v=>v===w[ERASE+1]);
   if(C)constant++;
   const r=trace(w,k);
   for(let j=0;j<r.length;j++)by[j]+=Number(r[j]);
   const d=r.indexOf(true);
   if(d>=0){sum+=d+1;n1++;if(C)c1++;}
   if(d<0)n0++;
   if(w.slice(ERASE+1).join('').includes('010')&&k==='marker010')assert(d>=0);
 }
 const vals={};
 for(const n of [1,2,4,7])vals[n]=by[n-1];
 const q=(p)=>by.findIndex(v=>v>=Math.ceil(p*n1))+1;
 assert(n0+n1===(1<<N));
 out[k]={cases:1<<N,observed_sync_at_or_before:vals,sync_by_7:n1,never_by_7:n0,
         median_if_sync:n1?q(.5):null,mean_if_sync:n1?sum/n1:null,
         constant_suffix_cases:constant,constant_suffix_sync:c1};
}
console.log(JSON.stringify(out,null,2));
