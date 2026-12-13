// node fixture.cjs (no dependencies).
const assert=require("node:assert/strict");
const clip=x=>Math.max(-2,Math.min(2,x)),sum=(a,b)=>clip(a+b);
function block(x){
 if(x.length===1)return x[0];
 const m=x.length/2;return sum(block(x.slice(0,m)),block(x.slice(m)));
}
function tree(x){
 const st=[];
 while(x.length){const k=2**Math.floor(Math.log2(x.length));st.push(block(x.slice(0,k)));x=x.slice(k);}
 return st.reduce(sum,0);
}
function run(w){
 let u=0,st=[],n=0,a=null,ns=0;
 for(const x of w){
  n++;ns+=+(Math.abs(u+x)>2);u=sum(u,x);
  let b=x,z=1;
  while(st.at(-1)?.[0]===z){const c=st.pop()[1];ns+=+(Math.abs(c+b)>2);b=sum(c,b);z*=2;}
  st.push([z,b]);let v=0;
  for(const [_,c] of st){ns+=+(Math.abs(v+c)>2);v=sum(v,c);}
  assert.equal(v,tree(w.slice(0,n)));
  if(n>=3&&!a&&u*v<0){
    assert(ns>0);
    a={n,u,v,ns};
  }
 }
 return a;
}
const groups=new Map(),res={scanned:0,closes:0,closes_reverse:0,both:0,reverse_different_boundary:0,reverse_opposite:0,prefix_checks:0,groups:0,ambiguous:0,close_length:{}};
for(let i=0;i<15625;i++){
 let n=i;const w=Array.from({length:6},()=>{const v=n%5-2;n=Math.floor(n/5);return v;});
 const t=run(w),r=run(w.slice().reverse());
 res.scanned++;res.closes+=+!!t;res.closes_reverse+=+!!r;res.both+=+!!(t&&r);
 if(t)res.close_length[t.n]=(res.close_length[t.n]??0)+1;
 const sign=x=>x?Math.sign(x.u):0;
 res.reverse_different_boundary+=+((t?.n??0)!==(r?.n??0));res.reverse_opposite+=+!!(t&&r&&sign(t)!==sign(r));
 for(let k=1;k<=6;k++){
  const p=w.slice(0,k),f=run(p);
  assert.equal(JSON.stringify(f),JSON.stringify(t&&t.n<=k?t:null));res.prefix_checks++;
  const key=JSON.stringify([k,p[0],p.at(-1),[-2,-1,0,1,2].map(z=>p.filter(x=>x===z).length),p.reduce((x,y)=>x+y)]);
  const g=groups.get(key)??new Map();
  const id=f?f.n+","+sign(f):"none";
  if(!g.has(id))g.set(id,p);groups.set(key,g);
 }
}
res.groups=groups.size;
const ambiguous=[...groups].filter(([k,g])=>g.size>1);
res.ambiguous=ambiguous.length;
const e=ambiguous[0];console.log(JSON.stringify({counts:res,example:e&&{witness:JSON.parse(e[0]),words:[...e[1]]}},null,2));