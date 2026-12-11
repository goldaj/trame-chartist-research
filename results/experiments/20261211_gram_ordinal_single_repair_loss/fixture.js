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
let closes=0,distinct=0,firstBad=0,hist={},both=0;let witness=null;
for(let u=0;u<4**8;u++){
 const w=Array.from({length:8},(_,j)=>(u>>j*2)&3),a=test(w);
 firstBad+=a.firstBad>0;
 if(a.lost){
  closes++;hist[a.lost]=(hist[a.lost]??0)+1;
  if(!a.firstPair||a.firstPair>a.lost){
   distinct++;if(witness===null)witness={w:w.slice(0,a.lost),edges:test(w.slice(0,a.lost)).edges};
  }else both++;
 }
}
return {words:4**8,closes,distinct,firstBad,hist,both,witness};
}
console.log(JSON.stringify(run()));
