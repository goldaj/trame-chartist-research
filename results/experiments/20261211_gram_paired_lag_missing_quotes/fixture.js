function run(){
function bounds(x,y,n){
 let mean=0,loose=0,rad=0;
 for(let i=1;i<n;i++){
  mean+=x[i]*(y[i]-y[i-1]);
  loose+=(y[i]===0)+(y[i-1]===0);
 }
 for(let j=0;j<n;j++)if(y[j]===0){
  const c=(j?x[j]:0)-(j+1<n?x[j+1]:0);rad+=Math.abs(c);
 }
 return {mean,loose,rad};
}
let closes=0,raw=0,loosePure=0,hist={},witness=null;
for(let u=0;u<6**7;u++){
 let v=u,x=[],y=[];
 for(let i=0;i<7;i++){const j=v%6;v=Math.floor(v/6);x.push(j>=3?1:-1);y.push((j%3)-1);}
 let prev=bounds(x,y,3),k=0,k0=0,kl=0;
 for(let n=4;n<=7;n++){
  const q=bounds(x,y,n);
  if(!kl&&Math.abs(q.mean)>q.loose)kl=n;
  if(!k0&&Math.abs(q.mean)>q.rad&&Math.abs(q.mean)<=q.loose)k0=n;
  if(!k&&Math.abs(prev.mean)<=prev.rad&&Math.abs(q.mean)>q.rad&&Math.abs(q.mean)<=q.loose){
   k=n;if(witness===null)witness={x:x.slice(0,n),y:y.slice(0,n),prev,q};
  }
  prev=q;
 }
 if(k){closes++;hist[k]=(hist[k]??0)+1;}
 if(k0)raw++;if(kl)loosePure++;
}
return {words:6**7,closes,raw,loosePure,hist,witness};
}
console.log(JSON.stringify(run()));
