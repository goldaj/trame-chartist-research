const pairs=[[0,3],[0,4],[1,4]];
const agg={n:0,activation:0,first:[0,0,0],bitmask:Array(8).fill(0),co:[0,0,0],opSum:[0,0],opLast:[0,0],zero:[0,0],compared:0,disagreeEcho:0};
function perm(w,pool){
 if(pool.length){for(const x of pool)perm([...w,x],pool.filter(y=>y!==x));return;}
 const sig=i=>[0,1,2].sort((a,b)=>w[i+a]-w[i+b]).join("");
 const [a,b,c,d]=[0,1,3,4].map(sig);
 const eq=[a===c,a===d,b===d];const mask=+(eq[0])+2*+(eq[1])+4*+(eq[2]);
 agg.n++;agg.bitmask[mask]++;eq.forEach((v,i)=>{agg.co[i]+=+v});
 const p=eq.indexOf(true);
 if(p<0)return;
 agg.first[p]++;agg.activation++;const [i,j]=pairs[p];
 for(let s=0;s<128;s++){
  const echo=[];
  for(let g=0;g<2;g++){
   const sum=k=>[k,k+1,k+2].reduce((z,l)=>z+((s>>l)&1?1:-1)*w[l]**(g+1),0);
   const v=sum(i),q=sum(j),d=Math.sign(q-v);echo.push(d);
   agg.zero[g]+=+(d===0);agg.opSum[g]+=+(d*(q+v)<0);agg.opLast[g]+=+(d*q<0);
  }
  agg.compared++;agg.disagreeEcho+=+(echo[0]!==echo[1]);
 }
}
perm([],[1,2,3,4,5,6,7]);
if(agg.n!==5040||agg.co.some(n=>n*6!==agg.n)||agg.compared!==agg.activation*128)throw Error("count");
console.log(JSON.stringify(agg,null,2));