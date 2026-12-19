// node fixture.js
const words=Array.from({length:256},(_,i)=>Array.from({length:8},(_,k)=>(i>>k)&1));
const y=words.map(w=>w[w[0]?7:1]);
const rules={
 dynamic:w=>w[w[0]?7:1],
 inverse:w=>w[w[0]?1:7],
 placebo:w=>w[w[2]?7:1],
 ...Object.fromEntries(Array.from({length:8},(_,i)=>["fixed_"+i,w=>w[i]]))
};
const res={};
for(const [name,fn] of Object.entries(rules)){
 const v=words.map(fn), c=[[0,0],[0,0]];
 v.forEach((b,i)=>c[b][y[i]]++);
 if(v.reduce((a,b)=>a+b,0)!==128||y.reduce((a,b)=>a+b,0)!==128)throw Error("unbalanced");
 const hit=c[0][0]+c[1][1], best=Math.max(...c[0])+Math.max(...c[1]);
 res[name]=[hit,best];
}
for(const [k,v] of Object.entries(res)){
 const n=k==="dynamic"?256:["fixed_1","fixed_7","placebo"].includes(k)?192:128;
 if(v[0]!==n||v[1]!==n)throw Error(k);
}
console.log(JSON.stringify(res));