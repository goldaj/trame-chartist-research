'use strict';
function audit(){
const steps=[[-1,-1],[-1,1],[1,-1],[1,1],[null,1],[-1,null]];
function parse(x,mode){
let set=new Set(),first=null,out=[];
for(let i=0;i<x.length;i++){
 const [a,b]=x[i];
 if(a===null||b===null){set.clear();first=null;continue}
 if(a!==b){if(first===null)first=i;set.add(a);continue}
 if(first!==null&&i-first>=2&&(mode==="duration"||set.size===2)){out.push([i,a]);}
 set.clear();first=null;
}
return out;
}
let diff=0,unique=0,tokenA=0,tokenB=0,traces=0,checks=0,swap=0;
for(let j=0;j<6**6;j++){
 const x=Array.from({length:6},(_,i)=>steps[Math.floor(j/6**i)%6]),a=parse(x,"two"),b=parse(x,"duration");
 for(let i=0;i<=x.length;i++){if(JSON.stringify(parse(x.slice(0,i),"two"))!==JSON.stringify(a.filter(v=>v[0]<i)))throw Error("prefix");checks++}
 const z=parse(x.map(([u,v])=>[v,u]),"two");
 if(JSON.stringify(a)!==JSON.stringify(z))swap++;
 const perm=[...x].reverse(),q=parse(perm,"two");unique+=q.length!==a.length;
 diff+=JSON.stringify(a)!==JSON.stringify(b);tokenA+=a.length;tokenB+=b.length;traces+=Boolean(a.length);
}
return {total:6**6,checks,diff,order_control_different:unique,token_candidate:tokenA,token_duration:tokenB,traces_candidate:traces,swap_violations:swap};
}
console.log(JSON.stringify(audit(), null, 2));
