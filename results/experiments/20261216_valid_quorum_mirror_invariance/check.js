function run(){
const assert=x=>{if(!x)throw Error("fixture");};
function walk(xs,m){
 const seen=new Set(),a=new Map(),out=[];
 for(const x of xs){
  const id=x.root+":"+x.id;
  if(m==="identity"&&seen.has(id))continue;
  seen.add(id);
  for(const [k,v] of a)if(x.time-v.time>2)a.delete(k);
  const own=m==="name"?x.name:x.root;
  a.set(own,x);
  const other=[...a].find(([k,v])=>own!==k&&v.sign===x.sign);
  if(other){out.push([x.time,x.sign,[id,other[1].root+":"+other[1].id].sort()]);a.delete(own);a.delete(other[0]);}
 }
 return out;
}
const ms=["name","root","identity"];
const z={traces:6**6,independent_equal_price_checks:0,expected_tokens:0,modes:Object.fromEntries(ms.map(m=>[m,{equal:0,more:0,fewer:0,early:0,late:0,created_first:0,lost_first:0}]))};
for(let n=0;n<6**6;n++){
 const xs=Array.from({length:6},(_,i)=>{const a=Math.floor(n/(6**i))%6;const root=Math.floor(a/2);return {root,id:i,name:"native"+root,sign:a%2,time:i*2};});
 const all=xs.flatMap(x=>[x,{...x,name:"mirror"+x.root,time:x.time+1}]);
 const truth=walk(xs,"identity");z.expected_tokens+=truth.length;
 for(const m of ms){
  const s=z.modes[m],res=walk(all,m);
  s.equal+=Number(JSON.stringify(truth)===JSON.stringify(res));
  s.more+=Number(res.length>truth.length);s.fewer+=Number(res.length<truth.length);
  if(res.length&&truth.length){s.early+=Number(res[0][0]<truth[0][0]);s.late+=Number(res[0][0]>truth[0][0]);}
  s.created_first+=Number(res.length>0&&truth.length===0);s.lost_first+=Number(res.length===0&&truth.length>0);
 }
}
for(const sign of [0,1])for(const root of [0,1]){
 const xs=[{root,id:0,name:"native"+root,sign,time:0,price:42},{root:1-root,id:0,name:"native"+(1-root),sign,time:1,price:42}];
 assert(walk(xs,"identity").length===1);z.independent_equal_price_checks++;
}
assert(z.modes.identity.equal===z.traces);
return z;

}
console.log(JSON.stringify(run(),null,2));
