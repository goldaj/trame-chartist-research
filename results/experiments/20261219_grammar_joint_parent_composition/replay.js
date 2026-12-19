function replay(){
const A=[-1,0,1], pair=A.flatMap(a=>A.map(b=>[a,b]));
const paths=pair.flatMap(a=>pair.map(b=>[...a,...b]));
const sum=a=>a.reduce((s,x)=>s+x,0), tag=a=>[...new Set(a.filter(Boolean))].join(",");
const combine=(a,b)=>{const s=[a,b].filter(Boolean).join(",");return s?[...new Set(s.split(","))].join(","):"";};
let n=0,naive=0,exact=0,excluded=0,adds=0,example=null;
for(const p of paths.filter(a=>sum(a)===0))for(let m=0;m<16;m++){
 const fit=(a,off)=>a.every((x,j)=>m&(1<<(j+off))||x===p[j+off]);
 const l=pair.filter(a=>fit(a,0)),r=pair.filter(a=>fit(a,2));
 const J=new Set(paths.filter(a=>fit(a,0)&&sum(a)===0).map(tag));
 const N=new Set(),E=new Set();
 const encode=a=>[...new Map(a.map(x=>[JSON.stringify([tag(x),sum(x)]),[tag(x),sum(x)]])).values()];
 for(const [x,s] of encode(l))for(const [y,t] of encode(r)){
  N.add(combine(x,y));if(s+t===0)E.add(combine(x,y));
 }
 const eq=(x,y)=>x.size===y.size&&[...x].every(z=>y.has(z));
 n++; if(!eq(J,N)){naive++;adds+=[...N].filter(x=>!J.has(x)).length;example??={p,m,exact:[...J],naive:[...N]};}
 if(!eq(J,E))exact++; if(!E.has(tag(p)))excluded++;
}
return {n,naive,exact,excluded,adds,example};
}
console.log(JSON.stringify(replay()));
