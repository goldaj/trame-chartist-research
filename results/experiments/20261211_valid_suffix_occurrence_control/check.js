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

let assertions=0,closes=0,nonoverlapTrivial=0,parentThree=0;
function brute(w,i,strict){
 const x=w[i-2],y=w[i-1],z=w[i],co=new Set(),pa=new Set();
 for(let j=1;j<i;j++){
  if(w[j-1]===y)pa.add(w[j]);
  if(j>=2&&w[j-2]===x&&w[j-1]===y&&(!strict||j<i-2))co.add(w[j]);
 }
 return co.size===1&&!co.has(z)&&pa.has(z)?pa.size:0;
}
for(let u=0;u<4**8;u++){
 const w=Array.from({length:8},(_,j)=>(u>>j*2)&3),a=test(w);
 let k=0;
 for(let i=2;i<8;i++){
  const n=brute(w,i,false);assertions++;
  if(!k&&n){
   k=i+1;if(n>=3)parentThree++;
   if(!brute(w,i,true))nonoverlapTrivial++;
  }
 }
 if(k!==a.k)throw Error('suffix mismatch');
 closes+=k>0;
}
return {assertions,closes,nonoverlapTrivial,parentThree};
}
console.log(JSON.stringify(run()));
