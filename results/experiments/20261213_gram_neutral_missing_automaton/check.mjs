const A=[-1,0,1,null];
const step=([last,n],x)=>x===0?[last,n]:[x,n+Number(last!==0&&last!==x)];
const uniq=a=>[...new Map(a.map(x=>[x.join(','),x])).values()];
function states(a){return a.reduce((r,x)=>uniq(r.flatMap(s=>(x==null?[-1,0,1]:[x]).map(v=>step(s,v)))),[[0,0]]);}
function words(a){if(!a.length)return [[]];return words(a.slice(1)).flatMap(t=>(a[0]==null?[-1,0,1]:[a[0]]).map(x=>[x,...t]));}
function cl(r){return r.every(x=>x[1]>0)?'yes':r.every(x=>x[1]===0)?'no':'unknown';}
let counts={}, ex=null, aTest=0;
const add=k=>counts[k]=(counts[k]||0)+1;
for(let w=0;w<1024;w++){
 const a=Array.from({length:5},(_,i)=>A[(w>>(2*i))&3]), missing=a.includes(null);
 const s=states(a), q=cl(s), imp=cl(states(a.map(x=>x??0)));
 if(missing)add('missing_words');
 add(q);if(s.length===1)add('full_state');
 if(q==='unknown')add('false_certainty_imputes_'+imp);
 if(!ex&&q==='unknown'&&imp==='no'&&a.includes(1)&&a.includes(0))ex={a,s};
 for(let k=0;k<=5;k++){
  const p=a.slice(0,k), f=states(p), b=uniq(words(p).map(x=>x.reduce(step,[0,0])));
  if(f.map(x=>x.join(',')).sort().join(';')!==b.map(x=>x.join(',')).sort().join(';'))throw Error('state');
  if(cl(f)==='yes'&&q!=='yes')throw Error('prefix certificate');
  aTest++;
 }
}
console.log(JSON.stringify({counts,ex,aTest}));