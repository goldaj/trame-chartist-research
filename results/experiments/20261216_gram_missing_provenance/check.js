const assert=require('node:assert/strict');
function rng(seed){let x=seed;return()=>{x^=x<<13;x^=x>>>17;x^=x<<5;return(x>>>0)/4294967296;};}
const W=256,N=768;
const names=['all_fixed','all_online','merged_fixed','merged_online','typed_fixed','typed_online','permuted','oracle'];
const create=()=>({n:0,brier:0,ll:0,acc:0});
function probs(Y,Z,perm){
 const features=[()=>0,z=>Number(z!==0),z=>z];
 const frozen=features.map(()=>Array.from({length:3},()=>[2,2]));
 for(let i=0;i<W;i++)features.forEach((f,j)=>frozen[j][f(Z[i])][Y[i]]++);
 const online=frozen.map(x=>x.map(r=>r.slice()));
 const P=[];
 for(let i=W;i<Y.length;i++){
  const q=(s,j,z)=>{const a=s[j][features[j](z)];return a[1]/(a[0]+a[1]);};
  const z=Z[i];
  P.push([...features.flatMap((f,j)=>[q(frozen,j,z),q(online,j,z)]),q(online,2,perm[i]),[.25+.5*.45/1.3,.25+.5*.55/.7,.5][z]]);
  features.forEach((f,j)=>online[j][f(z)][Y[i]]++);
 }
 return P;
}
let checks=0;const out={};
for(const scenario of ['stationary','collector_shift']){
 const res=Object.fromEntries(['all','missing','silent','collector'].map(k=>[k,names.map(create)]));
 for(let k=1;k<=96;k++){
  const random=rng(271531*k), Y=[], Z=[];
  for(let i=0;i<N;i++){
   const h=random()<.5, y=Number(random()<(h?.75:.25)), silent=random()<(h?.55:.15);
   const broken=random()<(scenario==='collector_shift'&&i>=W?.6:.1);
   Y.push(y);Z.push(broken?2:silent?1:0);
  }
  const perm=Z.slice(),abs=[];
  for(let i=W;i<N;i++)if(Z[i]!==0)abs.push(i);
  const a=abs.map(i=>Z[i]);
  for(let j=a.length-1;j>0;j--){const l=Math.floor(random()*(j+1));[a[j],a[l]]=[a[l],a[j]];}
  abs.forEach((i,j)=>perm[i]=a[j]);
  assert.deepEqual(Z.map(x=>x!==0),perm.map(x=>x!==0));
  assert.equal(Z.filter(z=>z===1).length,perm.filter(z=>z===1).length);
  const P=probs(Y,Z,perm),cut=W+29+(k*31)%450;
  const mut=Y.map((y,i)=>i<cut?y:1-y);
  assert.deepEqual(P.slice(0,cut-W+1),probs(mut,Z,perm).slice(0,cut-W+1));checks++;
  for(let i=W;i<N;i++){
   const z=Z[i], y=Y[i];
   for(const s of ['all',...(z?['missing',z===1?'silent':'collector']:[])]){
    for(const [j,p] of P[i-W].entries()){
     let a=res[s][j];a.n++;a.brier+=(p-y)**2;a.ll-=Math.log(y?p:1-p);a.acc+=p===.5?.5:Number(Number(p>.5)===y);
    }
   }
  }
 }
 out[scenario]=Object.fromEntries(Object.entries(res).map(([k,v])=>[k,Object.fromEntries(v.map((a,j)=>[names[j],{n:a.n,brier:a.brier/a.n,ll:a.ll/a.n,acc:a.acc/a.n}]))]));
}
console.log(JSON.stringify({checks,out},null,2));
