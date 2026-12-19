// node fixture.js
const rows=[
 {id:0,close:1,received:3,y:1},{id:1,close:2,received:2,y:0},
 {id:2,close:3,received:6,y:1},{id:3,close:4,received:4,y:0},
 {id:4,close:5,received:5,y:1},{id:5,close:6,received:6,y:0},
 {id:0,close:1,received:7,y:0,revision:true}
];
const eq=(a,b)=>{if(JSON.stringify(a)!==JSON.stringify(b))throw Error("unexpected");};
function play(log,useReceipt){
 const eligible=log.filter(x=>!x.revision);
 if(eligible.some(x=>x.received<x.close)||new Set(eligible.map(x=>x.id)).size!==6)throw Error("bad event");
 const at=x=>useReceipt?x.received:x.close;
 let state=0; const ledger=[], consumed=new Set(), order=[];
 for(let origin=0;origin<=8;origin++){
  for(const x of eligible.filter(x=>Math.max(at(x),x.close)<origin&&!consumed.has(x.id)).sort((a,b)=>at(a)-at(b)||a.id-b.id)){
   state=x.y; consumed.add(x.id); order.push(x.id);
  }
  if(origin<6) ledger.push(state);
 }
 return {ledger,order,hits:ledger.filter((x,i)=>x===eligible.find(y=>y.id===i).y).length};
}
const a=play(rows,true), b=play(rows,false);
eq(a.ledger,[0,0,0,0,1,0]);eq(a.order,[1,0,3,4,2,5]);eq(a.hits,4);eq(b.hits,5);
const altered=rows.map(x=>x.received>=4?{...x,y:1-x.y}:x);
eq(play(altered,true).ledger.slice(0,5),a.ledger.slice(0,5));
eq(play(rows.filter(x=>!x.revision),true),a);
console.log(JSON.stringify({causal:a.hits,leaked:b.hits,forecasts:a.ledger.length, assertions:6}));