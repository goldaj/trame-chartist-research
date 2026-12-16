const assert=require('node:assert/strict');
const alphabet=[-3,-1,0,1,3],N=7;
const key=JSON.stringify;
const rows=Array.from({length:5**N},(_,i)=>Array.from({length:N},(_,j)=>alphabet[Math.floor(i/5**j)%5]));
function parse(p,cross) {
 const closed=[];
 let b=null;
 for(const x of p){
  const u=Math.sign(x);
  if(!u||(cross&&b&&b[1]!==u)){
   if(b)closed.push([...b,0]);
   b=null;
  }
  if(!u)continue;
  if(!b)b=[u,u,0,0,0];
  b[1]=u;b[2]++;
  b[3]=Math.max(x,b[3]); b[4]=Math.min(x,b[4]);
 }
 return {closed,open:b?[...b,1]:null};
}
const append=m=>m.open?[...m.closed,m.open]:m.closed;
function sig(ds) {
 let x=0,skip=0;
 const p=ds.map(k=>{const prev=x;x+=k;if(prev*x<0)skip++;return x});
 const glob=[Math.max(0,...p),Math.min(0,...p),x,...alphabet.map(n=>ds.filter(x=>x===n).length)];
 const a=append(parse(p,false)),b=append(parse(p,true));
 return {p,b,skip,sig:[key(glob),key([glob,a]),key([glob,b.map(([s,e,n,hi,lo,o])=>[s,e,n,o])]),key([glob,b])]};
}
let stable=0;
for(const ds of rows){
 const z=sig(ds),head=parse(z.p.slice(0,3),true);
 const alt=sig(ds.map((x,i)=>i<3?x:-x));
 assert.deepEqual(head,parse(alt.p.slice(0,3),true));
 for(const pp of [z.p,alt.p])assert.deepEqual(head.closed,parse(pp,true).closed.slice(0,head.closed.length));
 stable++;
}
const data=rows.map(sig),out={n:rows.length,stable,anySkip:data.filter(z=>z.skip>0).length,thresholds:{}};
for(const depth of [3,5]){
 const maps=Array.from({length:4},()=>new Map());
 const target=data.map(({p,b,sig})=>{
  const y=Math.sign(p.find(x=>Math.abs(x)>=depth)||0);
  const witness=b.find(r=>r[3]>=depth||r[4]<=-depth);
  assert.equal(y,witness?witness[0]:0);
  sig.forEach((v,k)=>{
   const m=maps[k];if(!m.has(v))m.set(v,new Set());m.get(v).add(y);
  });
  return y;
 });
 const metric=maps.map((m,k)=>{
  const stat={certain:0,opposite:0,touchedCertain:0,ambiguousWithSkip:0};
  data.forEach((r,i)=>{
   const a=m.get(r.sig[k]);
   if(a.size===1){stat.certain++;if(target[i])stat.touchedCertain++;}
   if(a.has(-1)&&a.has(1)){stat.opposite++;if(r.skip)stat.ambiguousWithSkip++;}
  });
  return stat;
 });
 assert.equal(metric[3].certain,rows.length);
 out.thresholds[depth]={touched:target.filter(Boolean).length,metrics:metric};
}
console.log(JSON.stringify(out,null,2));
