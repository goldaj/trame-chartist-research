function run(){
function test(w){
 const short=Array(4).fill(0), pair=Array(16).fill(0), long=Array(64).fill(0);
 let k=0,all=0,parent=0,deep=0,witness=null;
 for(let i=1;i<w.length;i++){
  const a=w[i-1],z=w[i],bit=1<<z,s=short[a],p=w[i-2]*4+a;
  const wasPair=i>=2?pair[p]:0;
  if(!parent&&s&&(s&(s-1))===0&&!(s&bit))parent=i+1;
  if(wasPair&&(wasPair&(wasPair-1))===0&&!(wasPair&bit)){
   if(!all)all=i+1;
   if(!k&&((s&(s-1))!==0)&&(s&bit)){
    k=i+1;witness={context:w.slice(i-2,i),next:z,parentMask:s,childMask:wasPair};
   }
  }
  if(i>=3){
   const q=w[i-3]*16+p,u=long[q];
   if(!deep&&u&&(u&(u-1))===0&&!(u&bit)&&((wasPair&(wasPair-1))!==0)&&(wasPair&bit))deep=i+1;
   long[q]|=bit;
  }
  if(i>=2)pair[p]|=bit;
  short[a]|=bit;
 }
 return {k,all,parent,deep,witness};
}
let closes=0,noGuard=0,par=0,deep=0,hist={},witness=null;
for(let z=0;z<4**8;z++){
 const w=Array.from({length:8},(_,i)=>(z>>(2*i))&3),x=test(w);
 if(x.k){closes++;hist[x.k]=(hist[x.k]??0)+1;if(witness===null)witness={w:w.slice(0,x.k),...x.witness};}
 noGuard+=x.all>0;par+=x.parent>0;deep+=x.deep>0;
}
return {words:4**8,closes,noGuard,par,deep,hist,witness};
}
console.log(JSON.stringify(run()));
