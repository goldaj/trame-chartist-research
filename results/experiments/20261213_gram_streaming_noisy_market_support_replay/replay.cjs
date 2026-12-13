const X=[-1,1], st=new Set(["1,0,0"]);
const move=(s,x)=>{const [q,n,last]=s.split(",").map(Number);return n===4||(n>=1&&(last===x)===(q===1))?[x,0,0].join(","):[q,n+1,x].join(",")};
for(const s of st)for(const x of X)st.add(move(s,x));
const ids=[...st], all=(1<<ids.length)-1;
const m=X.map(x=>ids.map(s=>1<<ids.indexOf(move(s,x))));
function I(a,c){let r=0;for(let i=0;i<ids.length;i++)if((a>>i)&1)r|=m[c][i];return r}
const bit=(x,i)=>(x>>i)&1;
function F(x,n,k){let a=all,b=0;for(let i=n-1;i>=0;i--){const c=bit(x,i);b=I(b,c)|(i>=k?I(a,1-c):0);a=I(a,c)}return a|b;}
const one=a=>a!==0&&(a&(a-1))===0&&ids[Math.log2(a)].split(",")[1]==="0";
function validate(x,n,k,m0){let direct=new Set();for(const t of ids)
 for(let j=-1;j<n-k;j++){let s=t;for(let i=0;i<n;i++)s=move(s,X[bit(x,n-i-1)^(i===j)]);direct.add(s)}
 const mask=[...direct].reduce((z,s)=>z|(1<<ids.indexOf(s)),0);
 if(mask!==m0)throw Error("replay");return [...direct];
}
function fmt(w,n){return w.toString(2).padStart(n,"0").replaceAll("0","-").replaceAll("1","+");}
const key=([a,b])=>a+(all+1)*b,unkey=k=>[k%(all+1),Math.floor(k/(all+1))];
const S0=key([all,0]);const A=N=>[0,1].map(c=>{let [a,b]=unkey(N);return key([I(a,c),I(b,c)|I(a,1-c)])});
const states=new Map([[S0,A(S0)]]);
for(const [k,e] of states)for(const y of e)if(!states.has(y))states.set(y,A(y));
const endCache=new Map();for(const k of states.keys()){
 const [a,b]=unkey(k);endCache.set(k,Array.from({length:8},(_,e)=>{
  let z=a|b;for(let i=2;i>=0;i--)z=I(z,bit(e,i));
  return one(z)?ids[Math.log2(z)]:null;
 }));
}
function thin(w){
 let S=new Map(),res=[],max=0;
 for(let i=3;i<w.length;i++){
  const c=w[i-3],E=new Map();const put=(key,v)=>E.set(key,Math.min(E.get(key)??Infinity,v));
  put(states.get(S0)[c],1);
  for(const [k,n] of S)put(states.get(k)[c],n+1);
  S=E;max=Math.max(max,S.size);const z=w[i-2]*4+w[i-1]*2+w[i];
  let hit=null;for(const [k,n] of S){const end=endCache.get(k)[z];if(end&&(!hit||n+3<hit[1]))hit=[i+1,n+3,end];}
  res.push(hit);
 }
 return [res,max];
}
const fs=require('node:fs');const source=fs.readFileSync(process.argv[2],'utf8').trim().split('\n').map(JSON.parse);
const SHORT=["+---+-----+"," +---+++++--".trim()];
const rows={};
function stats(arr,n){const a=arr.filter(x=>x!==null).sort((a,b)=>a-b),k=a.length;return {n:k,pct:100*k/n,by15:a.filter(x=>x<=15).length,med:k?(a[Math.floor((k-1)/2)]+a[Math.floor(k/2)])/2:null}}
for(const [year,sha,R] of source){
 const N=R.length;
 const Q={any:[],any_adjacent:[],short:[],short_adjacent:[]};let max=0,earlier=0,earlier_adjacent=0,extra=0,extra_adjacent=0;
 for(const [w,mins] of R){
  const [results,m]=thin(w);max=Math.max(max,m);
  const x={any:null,any_adjacent:null,short:null,short_adjacent:null};
  for(let i=3;i<w.length;i++){
   const a=results[i-3]!==null;
   const good=mins[i]-mins[i-2]===2;
   const s=i>=10&&SHORT.includes(w.slice(i-10,i+1).map(c=>c?"+":"-").join(""));
   if(s&&!a)throw Error("short missed");
   for(const [k,v] of Object.entries({any:a,any_adjacent:a&&good,short:s,short_adjacent:s&&good}))if(v&&x[k]===null)x[k]=mins[i];
  }
  for(const [k,v] of Object.entries(x))Q[k].push(v);
  earlier+=x.short!==null&&x.any<x.short;earlier_adjacent+=x.short_adjacent!==null&&x.any_adjacent<x.short_adjacent;
  extra+=x.short===null&&x.any!==null;extra_adjacent+=x.short_adjacent===null&&x.any_adjacent!==null;
 }
 const M=Object.fromEntries(Object.entries(Q).map(([k,a])=>[k,stats(a,N)]));
 const expected=year==="2020"?[363,309,39]:[420,399,39];
 if(M.short.n!==expected[0]||M.short_adjacent.n!==expected[1]||M.short.by15!==expected[2])throw Error("prior replay mismatch");
 rows[year]={N,sha,...M,earlier,earlier_adjacent,extra,extra_adjacent,max_pairs_held:max};
}
console.log(JSON.stringify(rows,null,2));