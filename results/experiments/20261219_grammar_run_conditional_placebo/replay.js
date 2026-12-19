"use strict";
const A=[-1,0,1],ref=new Map();
for(let code=0;code<3**8;code++){
 let n=code,p=0,lo=0,hi=0,c=[0,0,0],s="";
 for(let i=0;i<8;i++){const a=n%3;n=Math.floor(n/3);s+=a;c[a]++;p+=A[a];lo=Math.min(p,lo);hi=Math.max(p,hi);}
 const k=[p,lo,hi,...c].join(",");
 if(!ref.has(k))ref.set(k,new Set());
 ref.get(k).add(s);
}
function make(end,low,high){
 const memo=new Map();
 const step=(p,c,l,h,a)=>{const d=c.slice();d[a]--;const v=p+A[a];return [v,d,l||v===low,h||v===high];};
 function count(p,c,l,h){
   if(p<low||p>high)return 0;
   if(c[0]+c[1]+c[2]===0)return Number(p===end&&l&&h);
   const k=[p,...c,Number(l),Number(h)].join(",");
   if(!memo.has(k)){let n=0;for(let a=0;a<3;a++)if(c[a])n+=count(...step(p,c,l,h,a));memo.set(k,n);}
   return memo.get(k);
 }
 function unrank(c,r){
   let state=[0,c,low===0,high===0], out="";
   if(r<0||r>=count(...state))throw Error("rank out of range");
   while(out.length<8){
     let a=0;
     for(;a<3;a++)if(state[1][a]){const next=step(...state,a),n=count(...next);if(r<n){state=next;out+=a;break;}r-=n;}
     if(a===3)throw Error("invalid rank");
   }
   return out;
 }
 return {count,unrank};
}
let validated=0,single=0,mismatches=0;
for(const [k,expected] of ref){
 const [end,lo,hi,...c]=k.split(",").map(Number),engine=make(end,lo,hi);
 const total=engine.count(0,c,lo===0,hi===0);
 if(total===1)single++;
 const found=new Set();
 for(let rank=0;rank<total;rank++)found.add(engine.unrank(c,rank));
 if(total!==expected.size||found.size!==total||[...found].some(x=>!expected.has(x)))mismatches++;
 validated+=found.size;
}
console.log(JSON.stringify({groups:ref.size,validated,single,mismatches}));
if(mismatches||validated!==6561)process.exitCode=1;
