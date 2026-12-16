// node check.mjs
function* w(n=6,a=0,b=0,s=""){
 if(a===n&&b===n){yield s;return;}
 if(a<n) yield* w(n,a+1,b,s+"+");
 if(b<n) yield* w(n,a,b+1,s+"-");
}
function enc(s){
 let age=0,p=0,sign=0,max=0;
 const closed=[];
 for(const [i,z] of [...s].entries()){
  const x=z==="+"?1:-1;
  if(age===0)sign=x;
  age++;p+=x;max=Math.max(max,Math.abs(p));
  if(!p){closed.push({i,d:age,sign,max});age=0;sign=0;max=0;}
 }
 return closed;
}
const groups={counts:new Set(),fixed:new Set(),clock:new Set(),bag:new Set(),sequence:new Set()};
const sameBag=new Map(),sameSeq=new Map();let total=0,prefixes=0,emitBefore=0,loo=null,alias=null;
for(const s of w()){
 total++;
 const g=enc(s); if(g.at(-1).i!==11) throw Error("not balanced");
 for(let i=0;i<=s.length;i++){
  if(JSON.stringify(enc(s.slice(0,i)))!==JSON.stringify(g.filter(x=>x.i<i)))throw Error("future rewrite");
  prefixes++;
 }
 if(g.length>1)emitBefore++;
 const fixed=s.match(/.{3}/g).map(a=>[...a].filter(v=>v==="+").length).join();
 const q=g.map(x=>[x.d,x.sign,x.max].join(":"));
 const bag=[...q].sort().join(),seq=q.join();
 for(const [k,v] of Object.entries({counts:6,fixed,clock:g.map(x=>x.d).join(),bag,sequence:seq}))groups[k].add(v);
 if(sameBag.has(bag)&&sameBag.get(bag).seq!==seq&&!loo)loo=[sameBag.get(bag),{s,seq,bag}];
 if(sameSeq.has(seq)&&!alias)alias=[sameSeq.get(seq),{s,seq,fixed}];
 sameBag.set(bag,{s,seq,bag});sameSeq.set(seq,{s,seq,fixed});
}
console.log(JSON.stringify({total,prefixes,emitBefore,states:Object.fromEntries(Object.entries(groups).map(([k,v])=>[k,v.size])),loo,alias},null,2));
