function scan(w,last=-1,mask=0,same=false){
  const cuts=[];
  for(let j=0;j<w.length;j++){
    const v=w[j];
    if(last!==-1&&last!==v){
      const o=1<<(3*last+v), r=1<<(3*v+last);
      if(mask&(same?o:r)){cuts.push(j+1);mask=0;}else mask|=o;
    }
    last=v;
  }
  return {last,mask,cuts};
}
function tr(w){return {n:w.length,apply:(l,m)=>scan(w,l,m)};}
function cat(a,b){return {n:a.n+b.n,apply:(l,m)=>{
  const x=a.apply(l,m),y=b.apply(x.last,x.mask);
  return {...y,cuts:x.cuts.concat(y.cuts.map(z=>z+a.n))};
}};}
const fmt=x=>JSON.stringify(x), eq=(a,b)=>{if(fmt(a)!==fmt(b))throw Error("different "+fmt([a,b]));};
const groups=new Map();
let distinctions=0, closure=0, fusion=0, prefix=0, largest=0, example=null;
for(let i=0;i<6561;i++){
  const w=Array.from({length:8},(_,j)=>Math.floor(i/3**j)%3);
  const x=scan(w),sym=scan(w.map(n=>(n+1)%3));
  eq(x.cuts,sym.cuts);
  let y=scan(w,-1,0,true);
  distinctions+=(fmt(x.cuts)!==fmt(y.cuts));closure+=+(x.cuts.length>0);
  for(let j=0;j<=8;j++){eq(x.cuts.filter(k=>k<=j),scan(w.slice(0,j)).cuts);prefix++;}
  for(let j=1;j<7;j++)for(let k=j+1;k<8;k++){
    const a=tr(w.slice(0,j)),b=tr(w.slice(j,k)),c=tr(w.slice(k));
    eq(x,cat(cat(a,b),c).apply(-1,0));eq(x,cat(a,cat(b,c)).apply(-1,0));fusion++;
  }
  const cnt=Array(12).fill(0);
  for(let j=0;j<8;j++){cnt[w[j]]++;if(j)cnt[3+3*w[j-1]+w[j]]++;}
  const key=fmt([w[0],w.at(-1),cnt]), out=fmt(x.cuts);
  if(!groups.has(key))groups.set(key,new Map);
  const m=groups.get(key);
  if(!example&&m.size&&!m.has(out)&&w.every((v,i)=>!i||w[i-1]!==v)&&m.values().next().value.every((v,i,a)=>!i||a[i-1]!==v)){const [k,v]=m.entries().next().value;example={w1:v,w2:w,cuts1:JSON.parse(k),cuts2:x.cuts};}
  m.set(out,w);largest=Math.max(largest,m.size);
}
console.log(JSON.stringify({words:6561,distinctions,closure,fusion,prefix,groups:groups.size,ambiguous:[...groups.values()].filter(x=>x.size>1).length,largest,example},null,2));
