// node fixture.cjs (no dependencies).
const assert=require("node:assert/strict");
const mark=(u,d)=>u>=3*d?1:u<=-3*d?-1:0;
function run(w,g,details){
 let a=w[0],b=w[0],c=1,t=0,A=null,B=null,trace=[];
 if(details)trace.push([1,t,a,b,c]);
 for(let i=1;i<w.length;i++){
  const d=g[i-1];t+=d;a*=2**d;b*=3**d;c*=4**d;a+=w[i]*c;b+=w[i]*c;
  assert(Number.isSafeInteger(a)&&Number.isSafeInteger(b)&&Number.isSafeInteger(c));
  const x=mark(a,c),y=mark(b,c);
  if(x)A??=[i+1,t,x];
  if(x&&y===x)B??=[i+1,t,x];
  if(details)trace.push([i+1,t,a,b,c]);
 }
 return {fast:A,both:B,...(details?{trace}:{} )};
}
const same=(a,b)=>a===b||a&&b&&a[0]===b[0]&&a[2]===b[2];
const len={};let sample=null,irregular=null,first=null;
for(const n of [6,7]){
 let s={words:0,fast_closes:0,double_closes:0,not_same:0,delay:0,not_closed:0,opposite:0,first_mismatch_origins:0};const unique=new Set();
 for(let i=0;i<4**n;i++){
  const w=Array.from({length:n},(_,k)=>[-2,-1,1,2][(i>>(2*k))&3]);
  for(let j=0;j<2**(n-1);j++){
   const d=Array.from({length:n-1},(_,k)=>1+((j>>k)&1));const {fast:a,both:b}=run(w,d,false);
   s.words++;s.fast_closes+=+!!a;s.double_closes+=+!!b;
   if(same(a,b))continue;
   assert(a);
   s.not_same++;s.delay+=+!!(b&&b[2]===a[2]);s.not_closed+=+!b;s.opposite+=+!!(b&&b[2]!==a[2]);
   const p=w.slice(0,a[0]),g=d.slice(0,a[0]-1);unique.add(JSON.stringify([p,g]));
   if(!irregular&&d.includes(2)){const d0=d.map(()=>1),q=run(w,d0,false);if(same(q.fast,q.both))irregular={w,d,...run(w,d,true),regular:run(w,d0,true)};}
   if(!sample){sample={w,d,...run(w,d,true),regular:run(w,d.map(()=>1),true)};first=n;}
  }
 }
 s.first_mismatch_origins=unique.size;len[n]=s;
 if(sample)break;
}
console.log(JSON.stringify({len,first,sample,irregular},null,2));