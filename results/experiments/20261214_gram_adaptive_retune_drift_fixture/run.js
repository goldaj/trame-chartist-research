const rng=s=>()=>{s^=s<<13;s^=s>>>17;s^=s<<5;return (s>>>0)/4294967296};
const modes=['fixed','expand','tail90','lag7','known'];
const res={};
for(const regime of ['stable','flip']){
 const out={};
 for(const n of modes)out[n]={tp:[0,0],tn:[0,0],p:[0,0],n:[0,0],negative:[0,0],changes:0,turns:[]};
 for(let k=0;k<32;k++){
  const r=rng(731818+(k+1)*47219),base=[],y=[],prefix=[0];
  for(let i=0;i<2300;i++){
   const latent=r()<.5?1:-1,phase=r()<.5?1:-1;
   let z=0;for(let j=0;j<24;j++)z+=(r()<.5+.18*phase*latent*(j%2?-1:1)?1:-1)*(j%2?-1:1);
   const target=(r()<.72?latent:-latent)>0,m=r();
   const marker=m<(regime==='flip'&&i>=1400?.2:.8)?phase:-phase;
   const predict=marker*z>0;base.push(predict);y.push(target);prefix.push(prefix.at(-1)+Number(predict===target));
  }
  for(const name of modes){
   let prev=0,turn=null;
   for(let i=500;i<2300;i++){
    const end=name==='fixed'?497:i-(name==='lag7'?10:3),beg=name==='tail90'?Math.max(0,end-90):0;
    const sign=name==='known'?(regime==='flip'&&i>=1400?-1:1):2*(prefix[end]-prefix[beg])>=end-beg?1:-1;
    const post=+(i>=1400);if(post&&sign<0&&turn===null)turn=i-1400;
    const q=sign>0?base[i]:!base[i],a=out[name];a.negative[post]+=+(sign<0);
    if(prev&&prev!==sign)a.changes++;prev=sign;
    if(y[i]){a.p[post]++;a.tp[post]+=+q;}else{a.n[post]++;a.tn[post]+=+!q;}
   }
   out[name].turns.push(turn);
  }
 }
 for(const v of Object.values(out)){
   v.ba=[0,1].map(j=>(v.tp[j]/v.p[j]+v.tn[j]/v.n[j])/2);
   v.orientationFlipsPerRun=v.changes/32;
   const a=v.turns.filter(t=>t!==null).sort((a,b)=>a-b);
   v.postNegativeFraction=v.negative[1]/(900*32);v.firstNegativeMedian=a.length?a[Math.floor(a.length/2)]:null;v.neverNegative=32-a.length;
   delete v.turns;
 }
 res[regime]=out;
}
console.log(JSON.stringify(res,null,2));