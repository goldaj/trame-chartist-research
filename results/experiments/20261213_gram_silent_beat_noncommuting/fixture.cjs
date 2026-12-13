// node fixture.cjs (no dependencies)
const assert=require("node:assert/strict");
const R=w=>w.filter((x,i)=>!i||x!==w[i-1]),N=w=>w.filter(x=>x!==0);
const on=(a,s)=>a.length>=3&&a.at(-3)===s&&a.at(-2)===-s&&a.at(-1)===s;
const which=(a,b,s)=>on(a,s)===on(b,s)?0:on(a,s)?1:2;
function stream(w,s){
 let A=[],B=[],u=0,v=0,token=null;
 for(let i=0;i<w.length;i++){
   const x=w[i];if(x){
     if(x!==u){A.push(x);u=x;}
     if(x!==v)B.push(x);
   }
   v=x;
   const a=which(A,B,s);
   if(a&&!token)token=[i+1,a];
   const p=w.slice(0,i+1);assert.deepEqual(A,R(N(p)));assert.deepEqual(B,N(R(p)));
 }
 return token;
}
const groups=new Map();
const words=6561,c={words,none:0,plus:0,minus:0,both:0,both_same_close:0,plus_A:0,plus_B:0,no_silence:0,noncommuting:0,prefix_checks:0};
for(let i=0;i<words;i++){
 let n=i;const w=Array.from({length:8},()=>{const x=n%3-1;n=Math.floor(n/3);return x;}).reverse();
 const a=stream(w,1),b=stream(w,-1);
 c.plus+=+!!a;c.minus+=+!!b;c.both+=+!!(a&&b);c.none+=+!(a||b);
 if(!w.includes(0)){c.no_silence++;assert(!a&&!b);}
 if(a&&b&&a[0]===b[0])c.both_same_close++;
 if(a){c.plus_A+=+(a[1]===1);c.plus_B+=+(a[1]===2);}
 const p=w.flatMap((x,k)=>x===0?[]:[[k,x]]);
 const sameAcross=p.some(([k,x],j)=>j>0&&k>p[j-1][0]+1&&x===p[j-1][1]);
 const diff=JSON.stringify(R(N(w)))!==JSON.stringify(N(R(w)));
 assert.equal(diff,sameAcross);c.noncommuting+=+diff;
 for(let k=1;k<=8;k++){
   const t=w.slice(0,k),f=N(t),h=[0,0,0];
   for(const z of t)h[z+1]++;
   const a2=stream(t,1),b2=stream(t,-1);
   c.prefix_checks+=2;
   assert.deepEqual(a2,a&&a[0]<=k?a:null);assert.deepEqual(b2,b&&b[0]<=k?b:null);
   const key=JSON.stringify([k,t[0],t.at(-1),h,f.filter((x,j)=>j>0&&x!==f[j-1]).length]);
   const g=groups.get(key)??{states:new Map(),prefixes:new Set()};
   if(g.prefixes.has(t.join(",")))continue;
   g.prefixes.add(t.join(","));
   if(!g.states.has(JSON.stringify(a2)))g.states.set(JSON.stringify(a2),t);
   groups.set(key,g);
 }
}
const contrasts=[...groups].filter(([k,g])=>g.states.size>1);
const ex=contrasts.reduce((u,v)=>!u||JSON.parse(v[0])[0]<JSON.parse(u[0])[0]?v:u,null);
console.log(JSON.stringify({...c,groups:groups.size,ambiguous:contrasts.length,example:ex&&{witness:JSON.parse(ex[0]),states:[...ex[1].states]}},null,2));