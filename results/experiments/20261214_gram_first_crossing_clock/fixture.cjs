const solve=(S,k,a,b,cap=Infinity)=>{
  let states=new Map([['0,0,2,0',-1]]);
  for(let n=0;n<S[0].length+S[1].length;n++){
    const next=new Map();
    for(const [key,t] of states){
      const [i,j,prev,h]=key.split(',').map(Number);
      for(let q=0;q<2;q++){
        const w=S[q][q?j:i]; if(!w)continue;
        const z=h+Number(prev!==2&&prev!==q), first=h<k&&z>=k;
        const u=Math.max(w[0],t+1,first?a:0);
        if(u>Math.min(w[1],first?b:Infinity)||z>cap)continue;
        const id=[i+(q===0),j+(q===1),q,z].join(',');
        next.set(id,Math.min(u,next.get(id)??Infinity));
      }
    }
    states=next;
  }
  return [...states.keys()].some(s=>cap!==Infinity||Number(s.split(',')[3])>=k);
};
const brute=(S,k)=>{
  const out=new Set();
  const go=(i,j,prev,t,h,x)=>{
    if(i===S[0].length&&j===S[1].length){out.add(x);return;}
    S.forEach((s,q)=>{
      const w=s[q?j:i];if(!w)return;
      const z=h+Number(prev!==2&&prev!==q);
      for(let u=Math.max(t+1,w[0]);u<=w[1];u++)
        go(i+(q===0),j+(q===1),q,u,z,h<k&&z>=k?u:x);
    });
  };
  go(0,0,2,-1,0,-1);return [...out].sort((a,b)=>a-b);
};
let seed=619;
const rng=n=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return (seed>>>16)%n;};
let counts={impossible:0,optional:0,guaranteed:0,infeasible:0,width:0,cells:0};
function check(S){
  const max=Math.max(...S.flat().map(w=>w[1]));
  for(let k=1;k<=3;k++){
    const p=Array.from({length:max+1},(_,x)=>x).filter(x=>solve(S,k,x,x));
    if(solve(S,k,-Infinity,Infinity,k-1))p.unshift(-1);
    const e=brute(S,k);
    if(JSON.stringify(p)!==JSON.stringify(e))throw Error(JSON.stringify({S,k,p,e}));
    counts.cells++;
    if(!p.length)counts.infeasible++;
    else if(p.at(-1)===-1)counts.impossible++;
    else if(p[0]===-1)counts.optional++;
    else counts.guaranteed++;
    if(p.filter(x=>x>=0).length>1)counts.width++;
  }
}
for(let i=0;i<256;i++)check([0,1].map(()=>Array.from({length:1+rng(4)},()=>{const l=rng(8);return [l,l+rng(5)];})));
const fix=[[[[0,0],[1,1]],[[2,2]]],[[[0,0],[1,3]],[[1,3]]],[[[4,4],[1,1]],[[0,0]]]];
for(const s of fix)check(s);
console.log(JSON.stringify({counts,fixtures:fix.map(s=>[1,2,3].map(k=>brute(s,k)))}));