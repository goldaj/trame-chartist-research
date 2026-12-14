const W=8, E=[-1,0,1];
const v=w=>{
 let p=w.lastIndexOf(1),m=w.lastIndexOf(-1);
 if(Math.min(p,m)<0)return null;
 return [p-m,W-1-Math.max(p,m)];
};
function check(a,b){if(!a)throw Error(b);}
const groups=new Map();
let excluded=0,shiftTests=0,changedOnExpiry=0;
for(let i=0;i<3**W;i++){
 let n=i,w=Array.from({length:W},()=>{let x=E[n%3];n=Math.floor(n/3);return x});
 let x=v(w);if(!x){excluded++;continue;}
 let [g,a]=x;
 if(!groups.has(g))groups.set(g,new Set());groups.get(g).add(a);
 let [p,m]=g>0?[a,a+g]:[a-g,a];
 check(p===W-1-w.lastIndexOf(1)&&m===W-1-w.lastIndexOf(-1),"inverse");
 let o=v([...w.slice(1),0]);
 if(o){check(o[0]===g&&o[1]===a+1,"silent slide");shiftTests++;}
 else changedOnExpiry++;
}
for(const [g,A] of groups)check(A.size===W-Math.abs(g)&&[...A].every(a=>a>=0&&a<W-Math.abs(g)),"age support");
const a=[1,-1,0,0,0,0,0,0],b=[0,0,0,0,0,0,1,-1];
check(v(a)[0]===v(b)[0]&&v(a)[1]!==v(b)[1],"fixture");
console.log(JSON.stringify({n:3**W,excluded,eligible:3**W-excluded,gap_states:groups.size,pair_states:[...groups.values()].reduce((s,A)=>s+A.size,0),shiftTests,changedOnExpiry,ambiguity_groups:[...groups.values()].filter(A=>A.size>1).length,example:{a,b,values:[v(a),v(b)]}},null,2));
