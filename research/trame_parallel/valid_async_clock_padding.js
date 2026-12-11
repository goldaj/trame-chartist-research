function sweep(n,c){
 let seen=0,unmasked=0,example=null;const pairBit=[0,0,0,1,0,2,4];
 const mask=(1<<(3*c))-1;
 function visit(i,seenPairs,prev,spoof,w){
  if(i===n){if(seenPairs===7){seen++;if(!spoof){unmasked++;example??=w;}}return;}
  for(let k=0;k<7;k++){
   let x=k,p=prev;for(let j=0;j<c;j++){x|=p&7;p>>=3;}
   visit(i+1,seenPairs|pairBit[k],((prev<<3)|k)&mask,spoof||x===7,[...w,k]);
  }
 }
 visit(0,0,0,false,[]);
 return {n,c,seen,unmasked,example};
}
function audit(){
 const checks=[];for(let c=0;c<=2;c++)for(let n=3;n<=7;n++){
  const r=sweep(n,c);
  if(Boolean(r.unmasked)!==(n>=2*c+3))throw Error("minimum width differs");
  checks.push(r);
 }
 return {checks};
}
console.log(JSON.stringify(audit(),null,2));