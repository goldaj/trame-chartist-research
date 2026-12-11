function run(){
function test(w){
 let best=0,all=0,last=0,first=0,seen=0,witness=null,firstEndpoint=0;
 const ends=[];
 for(let i=0;i<w.length;i++){
  let h=1,mask=1<<i,clen=0;
  for(let j=0;j<i;j++)if(w[j]<w[i]){
   const [len,common]=ends[j];
   if(len+1>h){h=len+1;mask=common|(1<<i);clen=1;}
   else if(len+1===h){mask&=common|(1<<i);clen++;}
  }
  ends.push([h,mask]);
  if(h>best){best=h;all=mask;last=1<<i;}
  else if(h===best){
   if(best>=2&&last&&(last&(last-1))===0&&!firstEndpoint)firstEndpoint=i+1;
   const old=all;all&=mask;last|=1<<i;
   if(best>=2&&old&&!all&&!first){first=i+1;witness={length:best,oldMask:old,latestMask:mask};}
  }
 }
 return {first,firstEndpoint,witness};
}
let closes=0,controls=0,different=0,firstExample=null,hist={},lengths={};
for(let i=0;i<4**8;i++){
 const w=Array.from({length:8},(_,j)=>(i>>(j*2))&3),r=test(w);
 if(r.first){
  closes++;hist[r.first]=(hist[r.first]??0)+1;lengths[r.witness.length]=(lengths[r.witness.length]??0)+1;
  if(r.first!==r.firstEndpoint&&firstExample===null)firstExample={w:w.slice(0,r.first),...r};
 }
 controls+=r.firstEndpoint>0;different+=r.firstEndpoint!==r.first;
}
return {words:4**8,closes,controls,different,firstExample,hist,lengths};
}
console.log(JSON.stringify(run()));
