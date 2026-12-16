function red(p){
 let z=[];
 for(const a of p){if(z.length&&z.at(-1)===-a)z.pop();else z.push(a);}
 return z;
}
function make(a,b){
 return a.flatMap(([p,v],i)=>(b>>i)&1?[v,p]:[p,v]);
}
function rec(a,i=0,w=[]){
 if(i===a.length)return [red(w).join(",")];
 const [p,v]=a[i];return rec(a,i+1,[...w,p,v]).concat(rec(a,i+1,[...w,v,p]));
}
const e=[[1,2],[-1,-2]];
if(red([1,2,-1,-2]).length!==4||red([1,2,-2,-1]).length!==0)throw Error("fixture");
if(JSON.stringify(rec(e).sort())!==JSON.stringify(Array.from({length:4},(_,j)=>red(make(e,j)).join(",")).sort()))throw Error("enumeration");
const result={packets:4096,full:0,first:0,last:0,length:0,abelian:0,firstAfterFirstTwo:0,budgetCases:16384};
function add(z){
 const words=Array.from({length:64},(_,i)=>red(make(z,i)));
 const raw=make(z,0);const totals=[1,2].map(n=>raw.filter(x=>x===n).length-raw.filter(x=>x===-n).length);
 for(const w of words){
  const s=[1,2].map(n=>w.filter(x=>x===n).length-w.filter(x=>x===-n).length);
  if(s[0]!==totals[0]||s[1]!==totals[1])throw Error("sum conservation");
 }
 const types={full:w=>w.join(","),first:w=>w[0]??0,last:w=>w.at(-1)??0,length:w=>w.length};
 for(const [key,f] of Object.entries(types))if(new Set(words.map(f)).size===1)result[key]++;
 for(let b=0;b<4;b++)if(new Set(words.filter((_,i)=>(i&3)===b).map(types.first)).size===1)result.firstAfterFirstTwo++;
 result.abelian++;
}
function enumerate(z=[]){if(z.length===6){add(z);return;}for(const p of [-1,1])for(const v of [-2,2])enumerate([...z,[p,v]]);}
enumerate();console.log(JSON.stringify(result,null,2));
