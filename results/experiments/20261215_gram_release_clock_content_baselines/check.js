console.log(JSON.stringify((()=>{
const se=(p,y)=>(p-y)**2;
let out={};
for(let gap of [2,8,24]){
 let n=0,e=0,hold=0,holdAtEvent=0,clockBs=0,freqBs=0,naiveBs=0,contentBs=0;
 for(let a=0;a<16;a++)for(let b=0;b<16;b++){
  const S=Array.from({length:4},(_,j)=>(a>>j)&1),D=Array.from({length:4},(_,j)=>(b>>j)&1);
  let prev=0,last=-1,localE=0;
  for(let t=0;t<4*gap;t++){
   const j=Math.floor(t/gap),r=t%gap;
   const clock=r===0?.5:r===1&&last!==j?1:0;
   const y=+(r===D[j]),k=y?S[j]:prev;
   n++;e+=y;localE+=y;hold+=prev===k;holdAtEvent+=y&&prev===k;
   clockBs+=se(clock,y);freqBs+=se(1/gap,y);naiveBs+=se(+(r===0),y);
   if(y){contentBs+=se(.5,S[j]);last=j;prev=k}
  }
  if(localE!==4)throw Error('arrival coverage');
 }
 if(holdAtEvent!==e/2||contentBs!==e/4)throw Error('fixture balance');
 out[gap]={predictions:n,editions:e,hold_all:hold/n,hold_at_edition:holdAtEvent/e,
  brier_arrival_conditional_clock:clockBs/n,brier_arrival_naive_schedule:naiveBs/n,brier_arrival_constant:freqBs/n,brier_content_constant:contentBs/e};
}
return out;
})(),null,2));
