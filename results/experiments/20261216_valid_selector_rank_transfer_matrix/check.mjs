// node check.mjs metrics_parent.json
import {readFileSync} from "node:fs";
import {createHash} from "node:crypto";
function audit(input){
 const r={};
 for(const h of ["H1","D1"]){
  const A=[["reference",[0,0]],...Object.entries(input).filter(([k])=>k.startsWith(h)).map(([k,v])=>[k,v.yearSet.map(y=>y.gain)])];
  let concord=0,discord=0,tieX=0,tieY=0,tieBoth=0;
  for(let i=0;i<A.length;i++)for(let j=i+1;j<A.length;j++){
   const x=Math.sign(A[i][1][0]-A[j][1][0]),y=Math.sign(A[i][1][1]-A[j][1][1]);
   if(x*y>0)concord++;else if(x*y<0)discord++;else if(!x&&!y)tieBoth++;else if(!x)tieX++;else tieY++;
  }
  if(concord+discord+tieX+tieY+tieBoth!==A.length*(A.length-1)/2)throw Error("pair accounting");
  const sort=i=>A.slice().sort((a,b)=>b[1][i]-a[1][i]);
  const k=concord+discord;
  r[h]={n:A.length,concord,discord,tieX,tieY,tieBoth,tau:(concord-discord)/Math.sqrt((k+tieX)*(k+tieY)),choose2020:sort(0)[0],hindsight2021:sort(1)[0],rank2021:sort(1).map(x=>x[0]).indexOf(sort(0)[0][0])+1};
 }
 return r;
}
if(process.argv[2]){
 const b=Buffer.from(readFileSync(process.argv[2],"utf8").trimEnd()+"\n","utf8");
 if(createHash("sha1").update("blob "+b.length+"\0").update(b).digest("hex")!=="260be02a7b088e9ae240273f772866a48cc460bf")throw Error("wrong parent metrics");
 console.log(JSON.stringify(audit(JSON.parse(b)),null,2));
}
