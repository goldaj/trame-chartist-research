const assert=x=>{if(!x)throw Error("assertion failed")};
function comp(n,k){
 if(k===1)return [[n]];
 let a=[];for(let i=0;i<=n;i++)for(const r of comp(n-i,k-1))a.push([i,...r]);return a;
}
function run(){
 let results={};const N=12, take=x=>Math.max(...x);let checks=0;
 for(let a=1;a<=4;a++)for(let b=1;b<=4;b++){
  let disagreements=0,ties=0,best={regret:-1},all=0;
  for(let p=0;p<=N;p++)for(const x of comp(p,a))for(const y of comp(N-p,b)){
   if(p===N-p)continue;
   all++;checks++;
   let signs=[p,N-p],topp=take(x),topn=take(y);
   if(topp===topn){ties++;continue;}
   if((p>N-p)===(topp>topn))continue;
   disagreements++;let k=p>N-p?a:b,regret=Math.abs(2*p/N-1);
   assert(regret<(k-1)/(k+1)+1e-12);
   if(regret>best.regret)best={regret,k,p,positive:x,negative:y};
  }
  results[a+"x"+b]={compared:all,token_ties:ties,disagreements,best:disagreements?best:null};
 }
 let u=[3,3] ,v=[4];
 let ds=arr=>take(arr)>take(v)?"up":"down";
 assert(ds(u)==="down"&&ds([6])==="up"&&u.reduce((a,b)=>a+b,0)===6&&6>4);
 return {checks,results,fixture:{positive_split:u,positive_joined:[6],negative:v,denominator:10}};
}
console.log(JSON.stringify(run(),null,2));
