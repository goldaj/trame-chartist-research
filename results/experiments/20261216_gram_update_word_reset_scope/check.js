const levels=[-2,0,2],sur=[-2,-1,0,1,2],reset=[-3,0,3],kinds=['net','daily','day_scope','word'];
const map=Object.fromEntries(kinds.map(k=>[k,new Map()]));let n=0,permutations=0,permutedWord=0;
function encode(a,b,c,after,scope){
 const s1=Math.sign(b-a),s2=Math.sign(c-b);
 const daily=after===1?'0/'+Math.sign(c-a):s1+'/'+s2;
 const flags=scope?String(scope===2&&after===2?1:2):'0';
 return {net:String(Math.sign(c-a)),daily,day_scope:daily+'|'+flags,word:[scope===2?'R':s1,scope===3?'R':s2].join('/')};
}
for(const a of levels)for(const scope of [0,2,3])for(const x of (scope===2?reset:sur))for(const y of (scope===3?reset:sur))for(const after of [1,2]){
 n++;const b=scope===2?x:a+x,c=scope===3?y:b+y;
 const label=+(scope!==0)+':'+ +(!scope&&(x*y<0));
 const sig=encode(a,b,c,after,scope),shift=encode(a+11,b+11,c+11,after,scope);
 for(const k of kinds){
  if(sig[k]!==shift[k])throw Error('translation-dependent');
  const g=map[k],a0=g.get(sig[k])??{N:0,types:{},samples:{}};
  a0.N++;a0.types[label]=(a0.types[label]??0)+1;a0.samples[label]??={levels:[a,b,c],scope,after};
  g.set(sig[k],a0);
 }
 if(scope===0&&after===1){
  const flip=encode(a,a+y,c,after,scope);
  if(flip.daily!==sig.daily)throw Error('changed daily net after permutation');
  permutations++;permutedWord+=+(flip.word!==sig.word);
 }
}
const arms={};
for(const [k,g] of Object.entries(map)){
 const rows=[...g.values()],bad=rows.filter(r=>Object.keys(r.types).length>1);
 arms[k]={codes:g.size,ambiguous_codes:bad.length,ambiguous_cases:bad.reduce((s,x)=>s+x.N,0),retro_decoded:rows.reduce((s,x)=>s+Math.max(...Object.values(x.types)),0),example:bad[0]?.samples??null};
}
console.log(JSON.stringify({n,permutations,permutedWord,arms},null,2));
