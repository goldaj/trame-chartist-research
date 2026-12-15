console.log(JSON.stringify((()=>{
const assert = (t) => {if (!t) throw new Error('invariant')};
const L=8;
const reference=(x)=> {let inds=x.slice(1).map((b,j)=>b!==x[j]?j+1:0).filter(Boolean);return [inds.length,inds[0]??L]};
const equal=(x,y)=>x.every((v,i)=>v===y[i]);
const patch=(x,edits)=> {
  const edges=new Set(edits.flatMap(i=>[i,i+1]).filter(j=>j>0&&j<L));
  const y=x.slice();for(const i of edits)y[i]=1-y[i];
  const [base,first]=reference(x);
  let d=0;for(const j of edges)d+=Number(y[j]!==y[j-1])-Number(x[j]!==x[j-1]);
  let earliest=L;for(let j=1;j<L;j++)if(y[j]!==y[j-1]){earliest=j;break}
  const out=[d];if(earliest!==first)out.push(earliest);
  return out;
};
let cases=0, frozen=0,net=0,exact=0,fields=0,delta=0,front=0,torn=0,intermediate=0;
for(let w=0;w<1<<L;w++){
 const x=Array.from({length:L},(_,i)=>(w>>i)&1);
 const before=reference(x);
 for(let i=0;i<L;i++)for(let j=i+1;j<L;j++){
  if(x[i]===x[j])continue;
  const stamp=20;
  const y=x.slice();y[i]=1-y[i];y[j]=1-y[j];
  const truth=reference(y),p=patch(x,[i,j]);
  const replay=t=>t<stamp?before.slice():[before[0]+p[0],p[1]??before[1]];
  assert(equal(replay(19),reference(x))&&equal(p,patch(x,[j,i]))&&p.length===patch(x,[j,i]).length);
  assert(equal(replay(20),truth));
  assert(y.reduce((a,b)=>a+b)===x.reduce((a,b)=>a+b));
  cases++; frozen+=equal(before,truth);net+=equal(before,truth);exact+=equal(replay(20),truth);fields+=p.length;delta+=p[0]!==0;front+=p.length===2;
  const draft=x.slice();draft[i]=1-draft[i];const mid=reference(draft);torn+=!equal(mid,truth);intermediate+=!equal(mid,truth)&&!equal(mid,before);
 }
}
return {cases,frozen,net,exact,meanAddedFields:fields/cases,deltaChanged:delta,firstBoundaryChanged:front,unbatchedNotFinal:torn,unbatchedInventedSummary:intermediate};
})(),null,2));
