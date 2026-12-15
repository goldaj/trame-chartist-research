function experiment(){
const words=(n)=>n===0?[[]]:words(n-1).flatMap(w=>[0,1,2].map(x=>[...w,x]));
const Q=(a)=>{const s=[...a].sort((x,y)=>x-y);return [1,3].map(p=>{const z=p*(s.length-1),h=z%4,i=(z-h)/4;return(4-h)*s[i]+h*s[Math.min(i+1,s.length-1)];});};
const flow=(a)=>{const u=Q(a),c=Q(a.slice(1,-1)),old=Q(a.slice(0,-1)),now=Q(a.slice(1));return [now.map((x,j)=>x-old[j]),u.map((x,j)=>x-c[j])];};
const N=new Map(),W=new Map();let zeroNet=0,compensating=0,bothNonzero=0,example=null;
for(const a of words(7)){
 const [n,h]=flow(a),[v,g]=flow([a[6],...a.slice(1,6),a[0]]);
 if(n.some((x,j)=>x!==-v[j]||h[j]!==g[j]))throw Error("symmetry");
 const n0=n.every(x=>x===0),g0=h.every(x=>x===0);
 zeroNet+=+n0;compensating+=+(n0&&!g0);bothNonzero+=+(!n0&&!g0);
 if(!example&&n0&&!g0)example={w:a,net:n,contrast:h};
 const k=n.join(","),z=k+"|"+h.map(Math.abs).join(",");
 if(!N.has(k))N.set(k,new Set());if(!W.has(z))W.set(z,new Set());
 N.get(k).add(h.join(","));W.get(z).add(h.join(","));
}
return {paths:2187,zeroNet,compensating,bothNonzero,netKeys:N.size,netAmbiguous:[...N.values()].filter(x=>x.size>1).length,
  netAbsKeys:W.size,netAbsAmbiguous:[...W.values()].filter(x=>x.size>1).length,example};
}
console.log(JSON.stringify(experiment(), null, 2));
