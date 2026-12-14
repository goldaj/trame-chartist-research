const rng=seed=>()=>{seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return (seed>>>0)/4294967296};
function many(seed,n){
 const u=rng(seed);
 return Array.from({length:n},()=>{const regime=u()<.5?1:3,d=u()<.5?-1:1, independent=u()<.5?-1:1;
  let x=0,A=0,v=[];
  for(let j=1;j<=16;j++){const q=.25*d+regime*(2*u()-1);x+=q;if(j<=8)A+=q*q;if(j===4||j===8||j===16)v.push(x);}
  const noise=Array.from({length:4},()=>regime*(2*u()-1)).reduce((a,b)=>a+b,0);
  const approx=Math.sqrt((v[0]**2/4+(v[1]-v[0])**2/4+(v[2]-v[1])**2/8)/3);
  return {v,regime,A:Math.sqrt(A/8),approx,y:noise+d>0,shadow:noise+independent>0};
 });
}
const tr=many(971523,25000),te=many(47955677,25000);
function transform(ds,arm){return ds.map((r,j)=>{
 if(arm==='raw')return r.v;
 const div=arm==='norm'?r.A:arm==='three'?r.approx:ds[(j+3571)%ds.length].A;
 return r.v.map(x=>x/Math.max(.05,div));
});}
function fit(v,tr,lab){
 const cuts=[0,1,2].map(j=>{const x=v.map(r=>r[j]).sort((a,b)=>a-b);return [x[Math.floor(x.length/3)],x[Math.floor(x.length*2/3)]];});
 const key=r=>r.map((x,j)=>x<=cuts[j][0]?0:x<=cuts[j][1]?1:2).join('');
 const c={};const prior=tr.filter(r=>r[lab]).length/tr.length;
 v.forEach((r,j)=>{const a=c[key(r)]??=[0,0];a[+tr[j][lab]]++;});
 return {occupied:Object.keys(c).length,predict:v=>{const a=c[key(v)]??[0,0];return (a[1]+1)/(a[0]+a[1]+2)>prior;}};
}
function score(pred,ds,labels,keep){let n=0,p=0,tn=0,tp=0;ds.forEach((r,j)=>{if(!keep(r))return;if(r[labels]){p++;tp+=+pred[j];}else{n++;tn+=+!pred[j];}});return {ba:(tp/p+tn/n)/2,p,n};}
const out={};
for(const name of ['raw','norm','three','scramble']){
 const x=transform(tr,name),z=transform(te,name);
 for(const lab of ['y','shadow']){
  const model=fit(x,tr,lab),pred=z.map(model.predict);
  out[name+'_'+lab]={occupied:model.occupied,all:score(pred,te,lab,()=>true),quiet:score(pred,te,lab,r=>r.regime===1),noisy:score(pred,te,lab,r=>r.regime===3)};
 }
}
console.log(JSON.stringify(out,null,2));