// node fixture.cjs (no dependencies).
const assert=require("node:assert/strict");
const z=x=>({x,p:0,n:0,loss:0});
function add(a,b){
 const t=a.x+b.x,x=Math.min(2,Math.max(-2,t)),o=t-x;
 return {x,p:a.p+b.p+ +(o>0),n:a.n+b.n+ +(o<0),loss:a.loss+b.loss+o};
}
function fold(w,tree=false){
 if(!tree)return w.map(z).reduce(add,z(0));
 const s=[];
 for(const a of w){
  let x=z(a),i=1;
  while(s.at(-1)?.i===i){x=add(s.pop().x,x);i*=2;}
  s.push({i,x});
 }
 return s.map(a=>a.x).reduce(add,z(0));
}
let prefixes=0,closes=0;const G=new Map(),W=new Set(),lengths={},res={};
for(let i=0;i<15625;i++){
 let n=i;const w=Array.from({length:6},()=>{const v=n%5-2;n=Math.floor(n/5);return v;});
 let first=0;
 for(let k=1;k<=6;k++){
  const h=w.slice(0,k),a=fold(h),b=fold(h,true),S=h.reduce((p,x)=>p+x,0);
  assert.equal(S-a.loss,a.x);assert.equal(S-b.loss,b.x);
  const event=k>=3&&a.x*b.x<0,alt=k>=3&&Math.min(a.loss,b.loss)<S&&S<Math.max(a.loss,b.loss);
  assert.equal(event,alt);prefixes++;
  if(!first&&event)first=k;
  const h0=[-2,-1,0,1,2].map(z=>h.filter(x=>x===z).length);
  const key=JSON.stringify([k,h[0],h.at(-1),h0,S,a.p,a.n,b.p,b.n]);
  const g=G.get(key)??{v:new Map(),f:new Set()};
  if(!g.v.has(event))g.v.set(event,{word:h,a,b});
  g.f.add(first);G.set(key,g);
 }
 if(first){closes++;lengths[first]=(lengths[first]??0)+1;}
}
assert.equal(closes,180);
const mixture=[...G].filter(([k,v])=>v.v.size>1);
const ex=mixture[0];console.log(JSON.stringify({prefixes,closes,lengths,groups:G.size,ambiguous_now:mixture.length,ambiguous_first:[...G.values()].filter(z=>z.f.size>1).length,example:{witness:JSON.parse(ex[0]),contrast:[...ex[1].v]}},null,2));