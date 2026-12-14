const rng=seed=>()=>{seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return (seed>>>0)/4294967296};
function many(seed,n,stable,noise=.05){
 const u=rng(seed);
 return Array.from({length:n},(_,i)=>{
 const period=u()<.5?3:5;let S=u()<.5?0:1, left=1+Math.floor(u()*period),v=[],truth=[];
 for(let j=0;j<30;j++){truth.push(S);v.push(u()<noise?1-S:S);left--;if(left===0){S=1-S;const p=u()<.5?3:5;left=stable?period:p;}}
 const a=v.slice(),r=rng(i+4570811);for(let z=a.length-1;z>0;z--){const g=Math.floor(r()*(z+1));[a[z],a[g]]=[a[g],a[z]];}
 return {v,a,y:S,truth,correct:v.map((x,j)=>j>0&&j+1<v.length&&v[j-1]===v[j+1]?v[j-1]:x)};
 });
}
function key(v,arm){
 const n=v.length-1,u=v[n],s=v.slice(-6),f=s.slice(1).filter((x,j)=>x!==s[j]).length;
 if(arm==='last')return String(u);
 if(arm==='hist')return [u,s.reduce((a,b)=>a+b,0)].join(',');
 if(arm==='fixed')return [0,1,2,4,6].map(z=>v[n-z]).join('');
 if(arm==='seq9')return [0,1,2,3,4,5,6,7,8].map(z=>v[n-z]).join('');
 if(arm==='space9')return [0,1,2,3,4,6,8,11,15].map(z=>v[n-z]).join('');
 let lengths=[],k=1;for(let i=1;i<v.length;i++){if(v[i]===v[i-1])k++;else{lengths.push(k);k=1;}}
 const end=lengths.length-1,L=lengths[end]??0,R=lengths[end-1]??0;
 if(arm==='cap32')return [u,Math.min(4,k),+(L>3),+(f>1)].join(',');
 return [u,Math.min(7,k),Math.min(7,L),Math.min(7,R),Math.min(7,f)].join(',');
}
const r={};
for(const stable of [true,false]){
 const tr=many(9371098,35000,stable);
 const trials=[many(564899114,35000,stable),many(564899114,35000,stable,.10)];
 const tag=stable?'stable':'redraw';
 for(const [z,te] of trials.entries()){
 let correct=0,harm=0,total=0;
 for(const t of te)for(let j=0;j<t.v.length;j++){total+=+(t.v[j]!==t.truth[j]);if(t.v[j]!==t.correct[j]){if(t.correct[j]===t.truth[j])correct++;else harm++;}}
 r[tag+'_preprocess_'+(z?10:5)]={correct,harm,total};
 }
 for(const arm of ['space9','events']){
 for(const prep of ['v','correct']){
  const code=t=>key(t[prep],arm);
  const c={};for(const t of tr){const a=c[code(t)]??=[0,0];a[t.y]++;}
  const keep=new Set(Object.keys(c).sort((a,b)=>(c[b][0]+c[b][1])-(c[a][0]+c[a][1])||a.localeCompare(b)).slice(0,511));
  const other=[0,0];for(const k of Object.keys(c))if(!keep.has(k)){other[0]+=c[k][0];other[1]+=c[k][1];}
  for(const [z,te] of trials.entries()){
  let tp=0,tn=0,p=0,n=0,b=0,cov=0;
  for(const t of te){const k=code(t);const good=keep.has(k);const a=good?c[k]:other;cov+=+good;const s=(a[1]+1)/(a[0]+a[1]+2);if(t.y){p++;tp+=+(s>.5);}else{n++;tn+=+(s<=.5);}b+=(s-t.y)**2;}
  r[tag+'_'+arm+'_'+prep+'_'+(z?10:5)]={occupied:keep.size+Number(other[0]+other[1]>0),ba:(tp/p+tn/n)/2,brier:b/te.length,known_fraction:cov/te.length};
  }}
 }
}
console.log(JSON.stringify(r,null,2));