console.log(JSON.stringify((()=>{
const W=[2,2,2,3,3,6],V=[-1,0,1], label=(x,m=6)=>x>=m?1:x<=-m?-1:0;
const arr=(n)=>W.map((_,j)=>V[Math.floor(n/3**j)%3]);
const out=Array.from({length:6},()=>({certified:0,wrong:0,zeroFillWrong:0,falseNeutral:0,falseDirectional:0}));
let starts=Array(6).fill(0), different=0, early=0, first_sum=0;
const allCompletions=(pre,rest,k=0)=>k===rest.length?[label(pre)]:V.flatMap(x=>allCompletions(pre+x*W[rest[k]],rest,k+1));
for(let n=0;n<729;n++){
 const x=arr(n);const truth=label(W.reduce((a,b,j)=>a+b*x[j],0));
 different+=label(x.reduce((a,b)=>a+b,0),2)!==truth;
 for(let shift=0;shift<6;shift++){
  let seq=W.map((_,j)=>(j+shift)%6),v=0,b=18,first=-1;
  for(let k=0;k<6;k++){
   let j=seq[k];v+=W[j]*x[j];b-=W[j];
   let low=label(v-b),high=label(v+b),known=low===high;
   const C=new Set(allCompletions(v,seq.slice(k+1)));
   if((C.size===1)!==known||(known&&!C.has(low)) || (first>=0&&!known))throw Error('certificat');
   if(known&&first<0){first=k;starts[k]++;first_sum+=k+1;early+=k<5}
   let stats=out[k];stats.certified+=known;stats.wrong+=known&&low!==truth;
   let F=label(v);
   stats.zeroFillWrong+=F!==truth;
   stats.falseNeutral+=F===0&&truth!==0;
   stats.falseDirectional+=F!==0&&F!==truth;
  }
  if(first<0)throw Error('complet');
 }
}
return {worlds:729,per_stage:4374,different,stages:out,starts,early,meanReceipts:first_sum/4374};
})(),null,2));
