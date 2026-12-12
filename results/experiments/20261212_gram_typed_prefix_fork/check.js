const T=[{d:2,ok:["R","B"]},{d:3,ok:["R"]}];
const step=(used,c,t)=>[-1,...T.flatMap((x,k)=>((1<<k)&used)||x.d<t||!x.ok.includes(c)?[]:[k])];
const mask=(u,k)=>k<0?u:u|1<<k;
const cost=k=>+(k>=0);
function opt(B,t=1,u=0){
  if(t>3)return 0;
  return Math.max(...step(u,B[t-1],t).map(k=>cost(k)+opt(B,t+1,mask(u,k))));
}
const count=(B,k)=>cost(k)+opt(B,2,mask(0,k));
const cases=[];
for(let c of ["-","R","B"])for(let d of ["-","R","B"]){
 const B=["R",c,d];
 const scores=step(0,"R",1).map(k=>count(B,k));
 const o=opt(B);
 if(o!==Math.max(...scores))throw Error("frontier incomplete");
 cases.push({suffix:[c,d], oracle:o, skip:scores[0], flexible:scores[1], red:scores[2]});
}
const a=cases.find(x=>x.suffix.join("")==="B-");
const b=cases.find(x=>x.suffix.join("")==="-R");
if(a.oracle!==2||b.oracle!==2||a.red!==2||b.flexible!==2||a.flexible!==1||b.red!==1||a.skip!==1||b.skip!==1)throw Error("fixture");
console.log(JSON.stringify({cases,worstRegret:["skip","flexible","red"].map(key=>Math.max(...cases.map(x=>x.oracle-x[key])))}));
