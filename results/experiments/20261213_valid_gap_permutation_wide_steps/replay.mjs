function run(A,step){
const out={cases:0,permutations:0,inevitable:0,synchronous:0,inevitableOnly:0,noCommonWithSameSign:0};let witness=null;
const fac=[1,1,2,6,24,120];
const nways=c=>fac[c.reduce((a,b)=>a+b,0)]/c.reduce((a,b)=>a*fac[b],1);
const meet=(b,g)=>b>0&&b+g<0?-1:b<0&&b+g>0?1:0;
const kk=(t,s)=>t*2+(s>0?1:0);
for(let z=0;z<Math.pow(A.length,5);z++){
 const body=Array.from({length:5},(_,i)=>A[Math.floor(z/Math.pow(A.length,i))%A.length]);
 const B=[0];for(let x of body)B.push(B.at(-1)+x);
 for(let m=0;m<=5;m++)for(let p=0;p<=5-m;p++){
  const init=[m,5-m-p,p],arr=init.flatMap((v,i)=>Array(v).fill((i-1)*step));
  out.cases++;out.permutations+=nways(init);
  const memo=new Map();
  function dp(c){
   const key=c.join(),prev=memo.get(key);if(prev)return prev;
   const look=Array(12).fill(0),j=5-c.reduce((a,b)=>a+b,0);
   if(j===5){look[0]=1;return look;}
   const sum=step*(p-c[2]-(m-c[0]));
   for(let i=0;i<3;i++)if(c[i]){
    const R=c.slice();R[i]--;
    const sign=meet(B[j+1],sum+(i-1)*step);
    if(sign)look[kk(j+1,sign)]+=nways(R);
    else{const rest=dp(R);for(let t=0;t<look.length;t++)look[t]+=rest[t];}
   }
   memo.set(key,look);return look;
  }
  const exact=dp(init),br=Array(12).fill(0),remain=init.slice();
  function enumWords(w){
   if(w.length===5){
    let g=0;for(let i=0;i<5;i++){g+=w[i];const x=meet(B[i+1],g);if(x){br[kk(i+1,x)]++;return;}}
    br[0]++;return;
   }
   for(let i=0;i<3;i++)if(remain[i]){remain[i]--;enumWords([...w,(i-1)*step]);remain[i]++;}
  }
  enumWords([]);
  if(exact.some((x,i)=>x!==br[i]))throw Error("DP differs from enumeration");
  const sync=[];
  for(let t=1;t<=5;t++){
   const lo=arr.slice(0,t).reduce((a,b)=>a+b,0),hi=arr.slice(5-t).reduce((a,b)=>a+b,0);
   if(meet(B[t],lo)!==0&&meet(B[t],lo)===meet(B[t],hi))sync.push(t);
  }
  if(sync.length){if(exact[0])throw Error("synchronous implies inevitable");out.synchronous++;}
  if(!exact[0]){
   out.inevitable++;
   if(!sync.length){
    out.inevitableOnly++;
    const signs=new Set();for(let j=2;j<exact.length;j++)if(exact[j])signs.add(j%2);
    if(signs.size===1)out.noCommonWithSameSign++;
    if(witness===null)witness={body,jumps:arr,firstDateSignDistribution:exact};
   }
  }
 }
}
return {out,witness};
}
function main(){
const base=run([-1,0,1],1);
if(base.out.inevitable!==1046||base.out.inevitableOnly!==0)throw Error("frozen fixture differs");
return {base,wideBody:run([-2,-1,0,1,2],1),wideBoth:run([-2,-1,0,1,2],2)};
}
console.log(JSON.stringify(main(),null,2));

