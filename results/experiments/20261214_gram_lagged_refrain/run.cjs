'use strict';
const assert=require('node:assert/strict');
function state(w) {
 if(w.length<12)return null;
 const x=w.slice(0,6),y=w.slice(6,12),dd=x.map((v,i)=>+(v!==y[i]));
 let max=0,run=0;
 for(const d of dd){run=d?run+1:0;max=Math.max(max,run);}
 return {t:12,mis:dd.reduce((a,b)=>a+b),run:max};
}
const g=new Map();
for(let j=0;j<4096;j++){
 const w=Array.from({length:12},(_,i)=>(j>>i)&1),T=state(w);
 const x=w.slice(0,6),y=w.slice(6);
 const p=x.reduce((s,k)=>s+k), transitions=x.reduce((s,k,i)=>s+(i>0&&x[i-1]!==k),0);
 const m=[y.join(''),p,transitions,T.mis].join('|');
 if(!g.has(m))g.set(m,{n:0,run:new Map()});
 const a=g.get(m);a.n++;
 if(!a.run.has(T.run))a.run.set(T.run,w.join(''));
 assert.deepEqual(T,state(w.map(v=>1-v)));
 assert.deepEqual(T,state([...w,1,1,0,1]));
 for(let i=0;i<12;i++)assert.equal(state(w.slice(0,i)),null);
}
const distinct=[...g].filter(([k,a])=>a.run.size>1);
const [key,x]=distinct[0];
console.log(JSON.stringify({n:4096,groups:g.size,multi_support:[...g.values()].filter(z=>z.n>1).length,distinguished:distinct.length,words_in_distinguished:distinct.reduce((l,[,a])=>l+a.n,0),fixture:{key,runs:[...x.run]}}));
