import {readFileSync} from "node:fs";
const H=3600000,stop=Date.UTC(2022,0,1);
const [a,b]=process.argv.slice(2);
function parse(data){
 const rows=new Map();
 for(const l of data.split(/\r?\n/)){
   if(!/^\d/.test(l))continue;
   const c=l.split("\t");if(c.length!==17)throw Error("columns");
   const q=[0,1,2,4,6,8,10,12,14].map(k=>Number(c[k]));if(!q.every(Number.isSafeInteger))throw Error("numeric");
   const [s,e]=q;if(e>=stop)continue;if(e<=s)throw Error("time");
   const key=s+":"+e;const val=q.slice(2).join(":");
   if(rows.has(key)&&rows.get(key).val!==val)throw Error("conflict");
   rows.set(key,{s,e,val,p:q.slice(6)});
 }
 return [...rows.values()];
}
const ov=(x,y)=>Math.max(0,Math.min(x.e,y.e)-Math.max(x.s,y.s));
const gate=e=>Math.ceil((e+H)/H)*H;
const med=x=>{if(!x.length)return null;const t=[...x].sort((a,b)=>a-b);return (t[(t.length-1)>>1]+t[t.length>>1])/2;};
const valid=x=>x.p[0]>0&&x.p[0]<=x.p[1]&&x.p[1]<=x.p[2];
const spreads=(x,y)=>(x.p[1]-x.p[0])-(y.p[1]-y.p[0]);
function audit(aa,bb){
 const pair=bb.map(x=>[x,[...aa].sort((a,b)=>ov(x,b)-ov(x,a)||a.e-b.e)[0]]).filter(([x,y])=>y&&ov(x,y)>=H/2);
 const details=pair.map(([x,y])=>[ov(x,y),x.e-y.e,gate(x.e)-gate(y.e),valid(x)&&valid(y),spreads(x,y)]);
 const am=new Map(),bm=new Map();
 for(const [rs,m] of [[aa,am],[bb,bm]])for(const x of rs){const k=gate(x.e);if(m.has(k))m.set(k,null);else m.set(k,x);}
 const exact=[...bm].filter(([k,x])=>x&&am.get(k)).map(([k,x])=>[x,am.get(k)]);
 return {root:aa.length,second:bb.length,overlapPairs:details.length,overlapMedianMin:med(details.map(q=>q[0]/60000)),endDeltaMedianMin:med(details.map(q=>q[1]/60000)),sameGate:details.filter(q=>q[2]===0).length,
  secondGateLater:details.filter(q=>q[2]>0).length,secondGateEarlier:details.filter(q=>q[2]<0).length,blockComparable:details.filter(q=>q[3]).length,
  secondWider:details.filter(q=>q[3]&&q[4]>0).length,spreadDiffMedianMs:med(details.filter(q=>q[3]).map(q=>q[4])),
  exactGatePairs:exact.length,exactGateOverlap30Min:exact.filter(([x,y])=>ov(x,y)>=H/2).length,exactGateOverlapMedianMin:med(exact.map(([x,y])=>ov(x,y)/60000)),
  rootBlockedGates:[...am.values()].filter(x=>!x).length,secondBlockedGates:[...bm.values()].filter(x=>!x).length};
}
const x={s:0,e:H-1},y={s:H/4,e:5*H/4};
if(ov(x,y)!==3*H/4-1||gate(y.e)-gate(x.e)!==H)throw Error("fixture");

console.log(JSON.stringify({root_blob:"4f88ed126b5b36c525656765306dad77a29d5db3",second_blob:"a38dcc484330da3ec194a3fe266b49d7adec032d",...audit(parse(readFileSync(a,"utf8")),parse(readFileSync(b,"utf8")))},null,2));
