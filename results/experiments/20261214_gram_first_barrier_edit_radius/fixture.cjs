function event(w){
 let s=0;for(let i=0;i<w.length;i++){s+=w[i];if(Math.abs(s)===2)return [Math.sign(s),i+1];}
 return [0,0];
}
function fast(w){
 const M=w.filter(x=>x>0).length, truth=event(w)[0];
 let z=new Map([['0,0',0]]);
 for(let i=0;i<w.length;i++){
    const step=new Map();
    for(const [k,d] of z){
      const [m,b]=k.split(',').map(Number);
      for(const v of [-1,1]){
        const n=m+(v===1),s=2*n-i-1;
        if(n>M||n+w.length-1-i<M)continue;
        const b2=b||(Math.abs(s)===2?Math.sign(s):0),key=[n,b2].join(',');
        step.set(key,Math.min(step.get(key)??Infinity,d+Number(v!==w[i])));
      }
    }
    z=step;
 }
 return Math.min(...[-1,0,1].filter(b=>b!==truth).map(b=>z.get([M,b].join(','))??Infinity))/2;
}
let count=0,splits=0,groups=0, ex=null, infinite=0;
for(const n of [4,6,8]){
 const all=Array.from({length:2**n},(_,k)=>Array.from({length:n},(_,i)=>(k>>i)&1?1:-1));
 const C=new Map();
 for(const w of all){
    const R=fast(w),s=w.reduce((a,b)=>a+b,0),[b,t]=event(w);
    const want=Math.min(...all.filter(v=>v.reduce((a,b)=>a+b,0)===s&&event(v)[0]!==b).map(v=>v.filter((x,i)=>x!==w[i]).length))/2;
    if(R!==want)throw Error('mismatch');
    const key=[s,b,t].join(',');
    const cells=C.get(key)??new Map();
    if(!cells.has(R))cells.set(R,w);C.set(key,cells);count++;infinite+=Number(!Number.isFinite(R));
 }
 for(const v of C.values()){
    groups++;if(v.size>1){splits++;ex??=[...v.entries()];}
 }
}
console.log(JSON.stringify({count,groups,splits,infinite,ex}));
