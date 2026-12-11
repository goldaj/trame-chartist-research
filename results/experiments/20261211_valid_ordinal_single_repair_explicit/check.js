function run(){
function test(w){
 let bad=false,local=false,all=0,firstBad=0,lost=0,firstPair=0,edges=[];
 for(let k=2;k<w.length;k++){
  if(w[k-2]<w[k]&&w[k]<w[k-1])local=true;
  for(let i=0;i<k-1;i++)for(let j=i+1;j<k;j++){
   if(w[i]<w[k]&&w[k]<w[j]){
    const b=(1<<i)|(1<<j)|(1<<k);
    if(!bad){all=b;firstBad=k+1;bad=true;}else all&=b;
    if(!firstPair&&edges.some(e=>(e&b)===0))firstPair=k+1;
    edges.push(b);
   }
  }
  if(!lost&&bad&&all===0&&!local)lost=k+1;
 }
 return {firstBad,lost,firstPair,edges};
}

function bad(w){
 for(let j=1;j<w.length-1;j++){
  const p=Math.min(...w.slice(0,j));
  for(let k=j+1;k<w.length;k++)if(p<w[k]&&w[k]<w[j])return true;
 }
 return false;
}
let checked=0,amb=0,repairNeedThree=0,localAdmitted=0,withoutDisjoint=0;
for(let z=0;z<4**8;z++){
 const w=Array.from({length:8},(_,i)=>(z>>(2*i))&3);
 let first=0,local=false,wog=0;
 for(let n=3;n<=8;n++){
  checked++;
  const u=w.slice(0,n);
  local ||= bad(u.slice(-3));
  if(!bad(u))continue;
  if(u.some((_,k)=>!bad(u.filter((_,m)=>m!==k))))continue;
  if(!wog)wog=n;
  if(!first&&!local)first=n;
 }
 const a=test(w);
 if(first!==a.lost)throw Error('erasure mismatch');
 if(wog)localAdmitted++;
 if(first){
  amb++;
  if(!a.firstPair||a.firstPair>first)withoutDisjoint++;
  const u=w.slice(0,first);let ok=false;
  for(let i=0;i<first-1;i++)for(let j=i+1;j<first;j++)if(!bad(u.filter((_,k)=>k!==i&&k!==j)))ok=true;
  if(!ok)repairNeedThree++;
 }
}
return {checked,amb,withoutDisjoint,repairNeedThree,withoutAdjacentGuard:localAdmitted};
}
console.log(JSON.stringify(run()));
