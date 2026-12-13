const lists=[[],[],[],[]];
for(let i=0;i<8;i++){const a=[1,2,4].map(x=>Number(Boolean(i&x)));lists[a.reduce((s,x)=>s+x,0)].push(a);}
const step=([z,c,k,n],a)=>{
  for(const x of a){
    c += Number(z!==x); z=x;
    if(c===k){c=0;n++;k=z?2:3;}
  }
  return [z,c,k,n];
};
const canon=a=>[...new Set(a.map(x=>x.join(',')))].sort().join(';');
const advance=(a,p)=>[...new Map(a.flatMap(s=>lists[p].map(w=>step(s,w))).map(s=>[s.join(','),s])).values()];
function replay(p,z){return p.reduce(advance,[[z,0,2,0]]);}
let n=0,exactN=0,exactK=0,exactFull=0, errors=0, example=null, prefixes=0;
for(let a=0;a<4;a++)for(let b=0;b<4;b++)for(let c=0;c<4;c++)for(let d=0;d<4;d++)for(let z=0;z<2;z++){
  const p=[a,b,c,d],st=[z,0,2,0]; let brute=[st], cur=[st];
  p.forEach((v,i)=>{
    cur=advance(cur,v);
    brute=brute.flatMap(s=>lists[v].map(w=>step(s,w)));
    if(canon(cur)!==canon(brute)||canon(cur)!==canon(replay(p.slice(0,i+1),z)))throw Error('states');
    prefixes++;
  });
  const sort=p.reduce((s,v)=>step(s,[...Array(v).fill(1),...Array(3-v).fill(0)]),st);
  const cset=new Set(cur.map(s=>s[3])),kset=new Set(cur.map(s=>s[2]));
  if(!cset.has(sort[3]))throw Error('tri admissible');
  n++;exactN+=Number(cset.size===1);exactK+=Number(kset.size===1);exactFull+=Number(cur.length===1);
  errors+=Number(cset.size>1);
  if(!example&&cset.size>1&&kset.size===1)example={p,z,states:cur};
}
console.log(JSON.stringify({n,exactN,exactK,exactFull,errors,prefixes,example}));