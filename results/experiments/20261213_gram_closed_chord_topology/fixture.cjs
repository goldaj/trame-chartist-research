// Run with Node: node fixture.cjs (no dependencies).
const assert=require("node:assert/strict");
const parse=w=>{
  let q=[[],[]], seen=0, C=[[],[]], out=[];
  w.forEach((v,i)=>{
    const a=v>>1,b=v&1;seen|=1<<a;
    if(q[a].length && q[a][0][1]!==b){
      const [j,s]=q[a].shift();C[a].push([j,i,s]);
    } else q[a].push([i,b]);
    if(seen===3&&q.every(z=>!z.length)){
      let cross=0,nest=0;
      for(const [x,y] of C[0])for(const [u,v] of C[1]){
        cross+=+(x<u&&u<y&&y<v||u<x&&x<v&&v<y);
        nest+=+(x<u&&v<y||u<x&&y<v);
      }
      out.push({end:i+1,cross,nest,spans:C.map(ar=>ar.map(([x,y,s])=>[y-x,s]).sort())});
      q=[[],[]];C=[[],[]];seen=0;
    }
  });
  return out;
};
const first=w=>{
  let n=[0,0],m=0;
  for(let i=0;i<w.length;i++){
    const a=w[i]>>1;m|=1<<a;n[a]+=(w[i]&1)?-1:1;
    if(m===3&&n.every(x=>x===0))return i+1;
  }
  return null;
};
const groups=new Map(),lengths={},alphabet=["A+","A-","B+","B-"];
let windows=0,prefixChecks=0,example=null,moreThanOne=0,disagreeWindows=0,maxDistinct=0;
for(let i=0;i<65536;i++){
  const w=Array.from({length:8},(_,k)=>(i>>(2*k))&3).reverse();
  const t=parse(w)[0];
  assert.equal(first(w),t?.end??null);
  if(!t)continue;
  const token=w.slice(0,t.end),counts=[0,0,0,0];
  for(const z of token)counts[z]++;
  for(let k=t.end;k<=8;k++){assert.deepEqual(parse(w.slice(0,k))[0],t);prefixChecks++;}
  const key=JSON.stringify([t.end,token[0],token.at(-1),counts,t.spans]);
  const top=JSON.stringify([t.cross,t.nest]);
  const g=groups.get(key)??{n:0,types:new Map()};
  g.n++;if(!g.types.has(top))g.types.set(top,token.map(x=>alphabet[x]));
  groups.set(key,g);windows++;lengths[t.end]=(lengths[t.end]??0)+1;
}
for(const [k,g] of groups){
  maxDistinct=Math.max(maxDistinct,g.types.size);
  if(g.types.size>1){moreThanOne++;disagreeWindows+=g.n;
    if(!example)example={witness:JSON.parse(k),topologies:[...g.types]};
  }
}
process.stdout.write(JSON.stringify({scanned:65536,windows,lengths,prefixChecks,groups:groups.size,moreThanOne,disagreeWindows,maxDistinct,example},null,2)+"\n");
