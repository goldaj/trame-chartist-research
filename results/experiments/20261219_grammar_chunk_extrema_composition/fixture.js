// node fixture.js
function direct(x){
 let net=0, hi=0, lo=0, ih=0, il=0;
 x.forEach((v,i)=>{net+=v; if(net>hi){hi=net;ih=i+1} if(net<lo){lo=net;il=i+1}});
 return [x.length,net,hi,lo,ih,il];
}
function combine(a,b){
 const [n,s,h,l,ih,il]=a,[m,t,H,L,iH,iL]=b;
 return [n+m,s+t,Math.max(h,s+H),Math.min(l,s+L),h>=s+H?ih:n+iH,l<=s+L?il:n+iL];
}
const key=JSON.stringify, small=new Map(), large=new Map();
let splitCount=0;
for(let i=0;i<729;i++){
 const w=Array.from({length:6},(_,j)=>Math.floor(i/(3**j))%3-1);
 const r=direct(w),k=key(r.slice(0,4)),l=key(r);
 small.set(k,(small.get(k)??0)+1);large.set(l,(large.get(l)??0)+1);
 for(let j=0;j<=6;j++)for(let k=j;k<=6;k++){
  const a=direct(w.slice(0,j)), b=direct(w.slice(j,k)), c=direct(w.slice(k));
  if(key(combine(combine(a,b),c))!==key(r)||key(combine(a,combine(b,c)))!==key(r))throw Error("composition");
  splitCount++;
 }
}
if(key(combine(direct([1]),direct([-1])))===key(combine(direct([-1]),direct([1]))))throw Error("order");
const collisions=m=>[...m.values()].reduce((s,c)=>s+c*(c-1)/2,0);
console.log(JSON.stringify({splitCount,withoutTime:[small.size,collisions(small)],withTime:[large.size,collisions(large)]}));