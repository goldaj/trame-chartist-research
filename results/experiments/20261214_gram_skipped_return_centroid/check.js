function scan(w){
 const h=[0],last=new Map([[0,0]]);let any=0,over=0, strict={i:0};
 for(let i=1;i<=w.length;i++){
  const x=h[i-1]+w[i-1];h.push(x);
  if(!over&&h.some(v=>v>0)&&h.some(v=>v<0))over=i
  if(last.has(x)){
   const a=last.get(x); if(!any)any=i;
   const u=h.slice(a+1,i).map(z=>z-x);
   if(!strict.i&&u.some(v=>v>0)&&u.some(v=>v<0)){
    const sw=u.findIndex((v,j)=>j>0&&Math.sign(v)!==Math.sign(u[j-1]));
    strict={i,a,u,area:Math.sign(u.reduce((a,b)=>a+b,0)),close:Math.sign(w[i-1]),jump:Math.sign(u[sw]),turns:u.slice(1).filter((v,j)=>Math.sign(v)!==Math.sign(u[j])).length};
   }
  }
  last.set(x,i);
 }
 return {...strict,any,over};
}
const g=[-2,-1,1,2], n=4**8, map=new Map();
let totals=[0,0], alias=[0,0], opposite=[0,0], zero=[0,0], areaOpp=[0,0], pairs=null, mirror=0;
function mom(u){return u.reduce((v,x,i)=>v+x*(2*i-u.length+1),0)}
for(let key=0;key<n;key++){
 let j=key;const w=Array.from({length:8},()=>{const v=g[j%4];j>>=2;return v});
 const q=scan(w);
 if(!q.i)continue;
 const x=Math.sign(mom(q.u)), mult=Number(q.turns>1);
 if(mom(q.u.slice().reverse())!==-mom(q.u))throw Error("reversal");
 mirror++;totals[mult]++;alias[mult]+=x===q.jump;opposite[mult]+=x*q.jump<0;zero[mult]+=x===0;areaOpp[mult]+=x*q.area<0;
 const k=JSON.stringify([q.i,q.a,q.u.reduce((a,b)=>a+b,0),w[q.a],w[q.i-1]]);
 if(!x)continue;
 const m=map.get(k);
 if(!m)map.set(k,{w:w.slice(0,q.i),i:q.i,a:q.a,x,jump:q.jump,u:q.u});
 else if(m.x===-x&&!pairs)pairs={one:m,two:{w:w.slice(0,q.i),i:q.i,a:q.a,x,jump:q.jump,u:q.u}};
}
console.log(JSON.stringify({n,totals,alias,opposite,zero,areaOpp,mirror,pairs}));