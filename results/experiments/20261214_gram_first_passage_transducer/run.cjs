const N=10,B=[-2,-1,0,1,2],states={};
function brute(w,e){
 for(let j=0;j<w.length;j++){e+=w[j];if(Math.abs(e)>=3)return [Math.sign(e),j+1];}
 return [0,e];
}
function ms(w){return {n:w.length,r:B.map(e=>brute(w,e))};}
function merge(a,b){return {n:a.n+b.n,r:a.r.map(x=>{if(x[0])return x;const y=b.r[x[1]+2];return y[0]?[y[0],y[1]+a.n]:y;})};}
const out={words:3**N,verified_entries:5*3**N,identity_errors:0,join_errors:0,associative_errors:0,bound3_unknown:0,bound3_errors:0,bound5_errors:0,bound4_collision:null};
const short=new Map(), E=ms([]), equal=(a,b)=>JSON.stringify(a)===JSON.stringify(b);
for(let k=0;k<out.words;k++){
 const w=Array.from({length:N},(_,i)=>Math.floor(k/3**i)%3-1),t=ms(w);
 if(!equal(merge(E,t),t)||!equal(merge(t,E),t))out.identity_errors++;
 if(!equal(merge(ms(w.slice(0,4)),ms(w.slice(4))),t))out.join_errors++;
 const a=ms(w.slice(0,3)),b=ms(w.slice(3,6)),c=ms(w.slice(6));
 if(!equal(merge(merge(a,b),c),merge(a,merge(b,c))))out.associative_errors++;
 let v=0,mi=0,ma=0,p={0:0};
 for(let j=0;j<N;j++){v+=w[j];mi=Math.min(mi,v);ma=Math.max(ma,v);if(p[v]===undefined)p[v]=j+1;}
 for(const [i,e] of B.entries()){
   const l=-3-e,h=3-e;
   for(const cap of [3,5]){
      if((mi<=l&&Math.abs(l)>cap)||(ma>=h&&Math.abs(h)>cap)){if(cap===3)out.bound3_unknown++;else out.bound5_errors++;continue;}
      const u=p[l]??Infinity,r=p[h]??Infinity;
      const x=Math.min(u,r)===Infinity?[0,e+v]:u<r?[-1,u]:[1,r];
      if(!equal(x,t.r[i]))out['bound'+cap+'_errors']++;
   }
 }
 const key=JSON.stringify([v,mi,ma,Array.from({length:9},(_,i)=>p[i-4]??null)]);
 const old=short.get(key);
 if(old&&!out.bound4_collision&&!equal(old.t,t))out.bound4_collision={left:old.w,right:w,summary:JSON.parse(key),leftTransitions:old.t.r,rightTransitions:t.r};
 if(!old)short.set(key,{w,t});
}
if(out.join_errors||out.associative_errors||out.identity_errors||out.bound3_errors||out.bound5_errors||!out.bound4_collision)throw Error('check failed');
console.log(JSON.stringify(out,null,2));
