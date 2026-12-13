function run(){
 const initial="1,0,0";
 const move=(s,x)=>{
   const [q,n,last]=s.split(",").map(Number);
   return n===4||(n>=1&&(last===x)===(q===1))?[x,0,0].join(","):[q,n+1,x].join(",");
 };
 const chars=[-1,1];
 const S=new Set([initial]);for(const s of S)for(const x of chars)S.add(move(s,x));
 const key=(a,b)=>a+"|"+b;
 const mk=(z,x)=>key(...z.split("|").map(s=>move(s,x)));
 const same=z=>{const [a,b]=z.split("|");return a===b};
 const I=[...S].filter(s=>s!==initial).map(s=>key(s,initial));
 const R=new Set(I);
 for(const z of R)for(const x of chars){const v=mk(z,x);if(!same(v))R.add(v);}
 let L=new Set(R);
 while(true){const next=new Set([...L].filter(z=>chars.some(x=>L.has(mk(z,x)))));if(next.size===L.size)break;L=next;}
 const shortest=z=>{
    const seen=new Set([z]),queue=[[z,0]];
    for(let i=0;i<queue.length;i++){
       const [p,d]=queue[i];if(same(p))return d;
       for(const x of chars){const q=mk(p,x);if(!seen.has(q)){seen.add(q);queue.push([q,d+1]);}}
    }
    return null;
 };
 const ex=key(move(initial,1),initial);
 if(mk(mk(ex,1),1)!==ex||same(mk(ex,1)))throw Error("cycle");
 const d=I.map(shortest);
 return {reachable_states:S.size,nontrivial_reset_states:I.length,nonidentical_reachable_pairs:R.size,
  can_stay_out_of_sync_forever:I.filter(z=>L.has(z)).length,can_sync_on_some_suffix:d.filter(x=>x!=null).length,
  maximal_shortest_sync:Math.max(...d.filter(x=>x!=null)),example_cycle:[ex,mk(ex,1),ex]};
}
console.log(JSON.stringify(run(),null,2));
