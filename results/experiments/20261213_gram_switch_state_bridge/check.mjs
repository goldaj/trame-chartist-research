const lists=[[],[],[],[]];
for(let i=0;i<8;i++){const a=[1,2,4].map(x=>Number(Boolean(i&x)));lists[a.reduce((s,x)=>s+x,0)].push(a);}
const ext=a=>[Math.min(...a),Math.max(...a)];
const num=(prev,a)=>a.reduce((s,x,i)=>s+Number(x!==(i?a[i-1]:prev)),0);
function audit(ss,prev){
 let exact=[[prev,0]], states=new Map([[prev,[0,0]]]), lo=0, hi=0;
 const trace=[];
 for(const p of ss){
   const cand=lists[p]; const ns=new Map(), increments=[];
   for(const [z,e] of states) for(const a of cand){
     const n=num(z,a),last=a.at(-1),old=ns.get(last)||[Infinity,-Infinity];
     ns.set(last,[Math.min(old[0],e[0]+n),Math.max(old[1],e[1]+n)]);
     increments.push(n);
   }
   const [u,v]=ext(increments);lo+=u;hi+=v;
   states=ns;
   exact=exact.flatMap(([z,n])=>cand.map(a=>[a.at(-1),n+num(z,a)]));
   const [l,h]=ext(exact.map(x=>x[1])); const q=[Math.min(...[...states.values()].map(x=>x[0])),Math.max(...[...states.values()].map(x=>x[1]))];
   if(q[0]!==l||q[1]!==h||q[0]<lo||q[1]>hi)throw Error('bounds');
   trace.push([l,h,lo,hi]);
 }
 return trace;
}
const stats=Array.from({length:3},()=>({prefixes:0,tighter:0,rescuedThresholds:0,tests:0}));
let example=null;
for(let a=0;a<4;a++)for(let b=0;b<4;b++)for(let c=0;c<4;c++)for(let z=0;z<2;z++){
 const ss=[a,b,c],t=audit(ss,z);
 t.forEach(([l,h,lo,hi],i)=>{
    const x=stats[i];x.prefixes++;x.tighter+=Number(l!==lo||h!==hi);
    for(let k=1;k<=3*(i+1);k++){
        x.tests++;
        if(lo<k&&k<=hi&&(k<=l||k>h))x.rescuedThresholds++;
    }
    if(i===2 && !example && (l!==lo||h!==hi))example={ss,z,t};
    if(JSON.stringify(audit(ss.slice(0,i+1),z).at(-1))!==JSON.stringify(t[i]))throw Error('future');
 });
}
console.log(JSON.stringify({stats,example}));