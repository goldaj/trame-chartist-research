const N=8;
function parse(w){
 const q={1:[],2:[]}, p=[], out=[null,null,null];
 for(let i=0;i<w.length;i++){
  const x=w[i], k=Math.abs(x), s=Math.sign(x), a=q[k];
  if(!a.length||a[0][1]===s){a.push([i,s]);continue}
  const [l,h]=a.shift();
  for(const z of p){
   const [u,v,j,g]=z;if(j===k)continue;
   const nested=l<u;
   const cf=u<l?g:h;
   const orient=k===2?Math.sign(h-g):Math.sign(g-h);
   if(u<l&&l<v&&!out[0])out[0]=[i+1,cf,orient];
   if(nested&&!out[1])out[1]=[i+1,cf,orient];
   if(!out[2])out[2]=[i+1,cf,orient]
  }
  p.push([l,i,k,h]);
 }
 return out;
}
const glyph=[-2,-1,1,2], seen=new Map();
let counts=[0,0,0], fronts=0, pre=0, different=0, changed=0, collision=null;
for(let key=0;key<4**N;key++){
 let h=key; const w=Array.from({length:N},()=>{const v=glyph[h%4];h=Math.floor(h/4);return v}), out=parse(w);
 out.forEach((v,i)=>{if(v)counts[i]++});
 if(out[0]&&out[0][0]!==out[2][0])fronts++;
 if(out[0]&&out[0][1]!==out[0][2])different++;
 const shift=w.map((x,i)=>Math.sign(x)*Math.abs(w[(i+1)%N]));
 if((out[0]?.[0]??0)!==(parse(shift)[0]?.[0]??0))changed++;
 for(let i=1;i<=N;i++){const a=parse(w.slice(0,i));if(JSON.stringify(a)!==JSON.stringify(out.map(v=>v&&v[0]<=i?v:null)))throw Error("prefix");pre++}
 const sort=w.slice().sort((a,b)=>a-b).join(",");
 if(!seen.has(sort))seen.set(sort,[w,out]);
 else{const [w0,a]=seen.get(sort);if(!collision&&!!a[0]!==!!out[0])collision={w0,a,w,out};}
}
console.log(JSON.stringify({n:4**N,counts,fronts,pre,different,changed,collision}));