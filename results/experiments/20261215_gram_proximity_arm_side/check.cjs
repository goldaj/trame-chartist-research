function run(){
let P=[[]];for(let i=0;i<6;i++)P=P.flatMap(p=>[-2,-1,0,1,2].map(x=>[...p,x]));
function seq(Z){
 let first=0,last=0,seen=new Set(),E=[];
 for(const d of Z){
   if(Math.abs(d)>2){last=Math.sign(d);if(!first)first=last;seen.add(last);}
   if(Math.abs(d)<=1&&first){
     E.push([first,last,seen.size]);first=last=0;seen=new Set();
   }
 }
 return E;
}
const stats={full:{events:0,mixed:0,flips:0},thin:{events:0,mixed:0,flips:0},gap:{events:0,mixed:0,flips:0},inconsistency:0,thin_only_events:0,lost_events:0};
for(const p of P){
 let a=0,X=p.map(x=>(a+=x)), f=seq(X),q=seq([X[0],X[2],X[4],X[5]]);
 for(const [k,E] of [["full",f],["thin",q],["gap",seq([X[1],X[4],X[5]])]]){
   const o=stats[k];o.events+=E.length;o.mixed+=E.filter(e=>e[2]>1).length;o.flips+=E.filter(e=>e[0]!==e[1]).length;
   if(E.some(e=>e[2]===1&&e[0]!==e[1]))stats.inconsistency++;
 }
 stats.thin_only_events+=Math.max(0,q.length-f.length);
 stats.lost_events+=Math.max(0,f.length-q.length);
}
return {paths:P.length,stats};
}
console.log(JSON.stringify(run(),null,2));
