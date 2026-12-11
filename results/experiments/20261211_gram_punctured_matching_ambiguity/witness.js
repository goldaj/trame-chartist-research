// exhaustive matching counts for continuous and punctured allowed lags
const plain=d=>d<=4,skip=d=>d===1||d===3;
function m(w,k,ok,examples=false){
 const a=[],b=[];
 for(let i=0;i<k;i++)(w[i]?a:b).push(i);
 if(a.length!==b.length)return [-1,[]];
 const z=[];let count=0;
 function back(i,mask,seq){
  if(i===a.length){count++;if(examples)z.push(seq);return;}
  for(let j=0;j<b.length;j++)if(!(mask&(1<<j))&&ok(Math.abs(a[i]-b[j])))back(i+1,mask|(1<<j),examples?[...seq,[a[i],b[j]]]:[]);
 }
 back(0,0,[]);
 return [count,z];
}
const counts={continuous:{},punctured:{}};let witness=null;
for(let n=4;n<=12;n+=2){
 for(const [name,ok] of [["continuous",plain],["punctured",skip]]){
  let sz=0;
  for(let i=0;i<2**n;i++){
   const w=i.toString(2).padStart(n,"0").split("").map(Number);
   let last=0,start=0;
   for(let j=4;j<=n;j+=2){
    const [q]=m(w,j,ok);if(q<0)continue;
    if(last>=2&&q===1){if(j===n){sz++;if(!witness&&name==="punctured")witness={w,start,end:j,prior:m(w,start,ok,true),after:m(w,j,ok,true)};}
      break;}
    last=q;start=j;
   }
  }
  counts[name][n]=sz;
 }
}
let blocked=null;
for(let i=0;i<8;i++)for(let k=i+1;k<8;k++)for(let j=0;j<8;j++)for(let l=j+1;l<8;l++){
 if(new Set([i,k,j,l]).size<4)continue;
 if(skip(Math.abs(i-l))&&skip(Math.abs(k-j))&&!(skip(Math.abs(i-j))&&skip(Math.abs(k-l))))blocked??={plus:[i,k],minus:[j,l],crossed:[Math.abs(i-l),Math.abs(k-j)],uncrossed:[Math.abs(i-j),Math.abs(k-l)]};
}
if(Object.values(counts.continuous).some(Boolean)||!blocked)throw Error("control");
console.log(JSON.stringify({counts,witness,blocked},null,2));
