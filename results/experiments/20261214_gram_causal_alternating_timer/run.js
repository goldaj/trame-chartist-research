const rng=seed=>()=>{seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return (seed>>>0)/4294967296};
function many(seed,n,stable){
 const u=rng(seed);
 return Array.from({length:n},(_,i)=>{
 const period=u()<.5?3:5;let S=u()<.5?0:1, left=1+Math.floor(u()*period),v=[];
 for(let j=0;j<30;j++){v.push(u()<.05?1-S:S);left--;if(left===0){S=1-S;const p=u()<.5?3:5;left=stable?period:p;}}
 const a=v.slice(),r=rng(i+4570811);for(let z=a.length-1;z>0;z--){const g=Math.floor(r()*(z+1));[a[z],a[g]]=[a[g],a[z]];}
 return {v,a,y:S};
 });
}
function key(v,arm){
 const n=v.length-1,u=v[n],s=v.slice(-6),f=s.slice(1).filter((x,j)=>x!==s[j]).length;
 if(arm==='last')return String(u);
 if(arm==='hist')return [u,s.reduce((a,b)=>a+b,0)].join(',');
 if(arm==='fixed')return [0,1,2,4,6].map(z=>v[n-z]).join('');
 let lengths=[],k=1;for(let i=1;i<v.length;i++){if(v[i]===v[i-1])k++;else{lengths.push(k);k=1;}}
 const end=lengths.length-1,L=lengths[end]??0,R=lengths[end-1]??0;
 if(arm==='cap32')return [u,Math.min(4,k),+(L>3),+(f>1)].join(',');
 return [u,Math.min(7,k),Math.min(7,L),Math.min(7,R),Math.min(7,f)].join(',');
}
const r={};
for(const stable of [true,false]){
 const tr=many(9371098,35000,stable),te=many(564899114,35000,stable);
 for(const arm of ['last','hist','fixed','cap32','events','shuffled']){
  const code=t=>key(arm==='shuffled'?t.a:t.v,arm);
  const c={};for(const t of tr){const a=c[code(t)]??=[0,0];a[t.y]++;}
  let tp=0,tn=0,p=0,n=0,b=0;
  for(const t of te){const a=c[code(t)]??[0,0];const s=(a[1]+1)/(a[0]+a[1]+2);if(t.y){p++;tp+=+(s>.5);}else{n++;tn+=+(s<=.5);}b+=(s-t.y)**2;}
  r[(stable?'stable':'redraw')+'_'+arm]={occupied:Object.keys(c).length,ba:(tp/p+tn/n)/2,brier:b/te.length};
 }
}
console.log(JSON.stringify(r,null,2));