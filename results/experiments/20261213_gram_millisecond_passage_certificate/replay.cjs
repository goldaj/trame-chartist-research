function signed(s,B){return s>=B?1:s<=-B?-1:0;}
function totals(a){return a.reduce(([p,n],x)=>x>0?[p+x,n]:[p,n-x],[0,0]);}
function certificate(T,B){
 let s=0; const O=[];
 for(let i=0;i<T.length;i++){
    const [p,n]=T[i],plus=s+p>=B,minus=s-n<=-B;
    if(plus&&minus)return "ambiguous";
    if(plus||minus)O.push(`${i}:${plus?1:-1}`);
    if(O.length>1)return "ambiguous";
    s+=p-n;
    if(signed(s,B))return O[0];
 }
 return O.length?"ambiguous":"none";
}
function ordered(G,B){let s=0;for(let i=0;i<G.length;i++)for(const a of G[i]){s+=a;const c=signed(s,B);if(c)return `${i}:${c}`}
 return "none"}
const PERM=[[0,1,2],[0,2,1],[1,0,2],[1,2,0],[2,0,1],[2,1,0]];
function brute(G,B){
 const W=G.map(w=>PERM.map(p=>p.map(i=>w[i]))),R=new Set();
 for(const a of W[0])for(const b of W[1])R.add(ordered([a,b],B));
 return R.size===1?[...R][0]:"ambiguous";
}
const U=[-4,-2,-1,1,2,4],n=U.length**6,B=3;
let certainCross=0,nothing=0,amb=0,forced=0,example=null;
for(let v=0;v<n;v++){
 let t=v,W=[];for(let i=0;i<6;i++){W.push(U[t%U.length]);t=Math.floor(t/U.length);}
 const G=[W.slice(0,3),W.slice(3)],T=G.map(totals);
 const a=certificate(T,B),b=brute(G,B),now=ordered(G,B);
 if(a!==b)throw Error("certificate mismatch");
 if(a!==certificate(G.map(x=>totals([...x].reverse())),B))throw Error("permutation");
 if(signed(W.reduce((x,y)=>x+y,0),B)!==signed(T.reduce((s,[x,y])=>s+x-y,0),B))throw Error("terminal");
 if(a==="ambiguous"){amb++;if(!example)example={groups:G,ordered:now,certificate:a};}else if(a==="none")nothing++;else certainCross++;
 forced+=now!==a;
}
console.log(JSON.stringify({scenarios:n,permutations_each:36,threshold_fixture:B,unique_first_passage:certainCross,no_passage:nothing,ambiguous:amb,arbitrary_fixed_order_disagrees:forced,example},null,2));