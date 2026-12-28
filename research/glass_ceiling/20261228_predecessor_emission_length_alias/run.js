function run(){
const assert=(x,m)=>{if(!x)throw Error(m)};
function word(u,n){let x=[];for(let i=0;i<n;i++){x.push(u%3-1);u=Math.floor(u/3)}return x}
function emit(p,q,mode,cap=8,forced=null){let e=Array(p.length).fill(0),s=0,n=0;
for(let v of q){s+=v;for(let j=0;j<p.length;j++)e[j]+=+(v!==p[(n+j)%p.length]);n++;let err=mode==="C"?Math.min(...e):e[0];if(forced!==null?n===forced:n===cap||(n>=2&&err>=2))return [n,Math.sign(s),Math.sign(2*err-n),err];}throw Error("incomplete")}
let counts={C:{pairs:0,aliases:0,states:new Set(),cross:new Set(),cross_diff:0,first_cross:null},P:{pairs:0,aliases:0,states:new Set(),cross:new Set(),cross_diff:0,first_cross:null}},checks=0;
for(let l=2;l<=5;l++)for(let u=0;u<3**l;u++){let p=word(u,l);for(let v=0;v<3**8;v++){let q=word(v,8),c=emit(p,q,"C"),a=emit(p,q,"P");
for(let [mode,z,other] of [["C",c,"P"],["P",a,"C"]]){let t=counts[mode];assert(z[2]===Math.sign(4-z[0]),"length alias");assert(z[3]===2||z[0]===8&&z[3]<2,"trigger");t.pairs++;t.aliases++;t.states.add(z.slice(0,3).join(","));
let x=emit(p,q,other,8,z[0]);assert(z[0]===x[0]&&z[1]===x[1],"same clock");t.cross.add(x.slice(0,3).join(","));if(x[2]!==z[2]){t.cross_diff++;if(!t.first_cross)t.first_cross={p,q:q.slice(0,z[0]),native:z,cross:x}}checks+=3}
}}
return {checks,modes:Object.fromEntries(Object.entries(counts).map(([m,t])=>[m,{...t,states:[...t.states].sort(),cross:[...t.cross].sort()}]))}}
if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(run(),null,2));