console.log(JSON.stringify((()=>{
const vec=(x,k,n)=>Array.from({length:n},(_,i)=>Math.floor(x/k**i)%k);
const cnt=x=>x.filter(v=>v>0).length;
const bounds=x=>[cnt(x.map(v=>v-1)),cnt(x.map(v=>v+1))];
const comp=(a,b)=>a[0]>b[1]?1:a[1]<b[0]?-1:a[0]===a[1]&&b[0]===b[1]&&a[0]===b[0]?0:null;
const exhaustive=x=>new Set(Array.from({length:27},(_,j)=>cnt(vec(j,3,3).map((w,i)=>w-1+x[i]))));
let result={},sample=null;
for(let d of [0,-2,2]){
 let n=0,raw=0,rawBad=0,rawWrongRelation=0,cert=0,certEq=0,certBad=0,trueDifference=0;
 for(let j=0;j<125;j++){
  const A=vec(j,5,3).map(x=>x-2),B=A.map(x=>x+d);const z=Math.sign(cnt(A)-cnt(B));
  for(let k=0;k<729;k++){
   const error=vec(k,3,6).map(x=>x-1);
   const a=A.map((x,i)=>x+error[i]),b=B.map((x,i)=>x+error[i+3]);
   const u=bounds(a),v=bounds(b);
   if(cnt(A)<u[0]||cnt(A)>u[1]||cnt(B)<v[0]||cnt(B)>v[1])throw Error('contenance');
   const c=comp(u,v),p=Math.sign(cnt(a)-cnt(b)),r=comp(v,u);
   if((c===null)!==(r===null)||(c!==null&&c!==-r))throw Error('symétrie');
   n++;trueDifference+=z!==0;raw+=p!==0;rawBad+=p!==0&&p!==z;rawWrongRelation+=p!==z;
   cert+=c!==null&&c!==0;certEq+=c===0;certBad+=c!==null&&c!==z;
   if(k%137===0){
    for(let [X,Y] of [[a,u],[b,v]]){
     const Z=[...exhaustive(X)];if(Math.min(...Z)!==Y[0]||Math.max(...Z)!==Y[1])throw Error('frontières');
    }
   }
   if(d===0&&p!==0&&c===null&&!sample)sample={a,b,u,v,latentCount:cnt(A),nominal:p};
  }
 }
 result[d]={n,trueDifference,rawDifferences:raw,rawFalseOrReversedDifferences:rawBad,rawWrongRelation,certifiedDifferences:cert,certifiedEqual:certEq,certifiedWrong:certBad};
}
return {result,sample};
})(),null,2));
