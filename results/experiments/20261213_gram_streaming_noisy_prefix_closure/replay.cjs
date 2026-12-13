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
function brute(w){
 let res=[];for(let i=3;i<w.length;i++){
  let hit=null,n=0;
  for(let j=i-3;j>=0;j--){
   let x=0;for(let k=j;k<=i;k++)x=2*x+w[k];
   n=i-j+1;
   // Direct version reads an array to avoid 32-bit truncation on longer prefixes.
   let a=all,b=0;for(let k=j;k<=i;k++){const c=w[k];b=I(b,c)|(i-k>=3?I(a,1-c):0);a=I(a,c);}
   if(one(a|b)){hit=[i+1,n,ids[Math.log2(a|b)]];break;}
  }
  res.push(hit);
 }return res;
}
function short(w){const s=w.map(c=>c?"+":"-").join("");const L=["+---+-----+"," +---+++++--".trim()].map(v=>s.indexOf(v)).filter(x=>x>=0);return L.length?Math.min(...L)+11:null;}
let seed=17n;
function next(){seed=BigInt.asUintN(64,seed^(seed<<13n));seed=BigInt.asUintN(64,seed^(seed>>7n));seed=BigInt.asUintN(64,seed^(seed<<17n));return Number(seed&1n);}
function suite(W){
 let full=0,shortCount=0,earlier=0,newFound=0,max=0;
 for(const w of W){
   const [c,m]=thin(w), ref=brute(w);
   if(JSON.stringify(c)!==JSON.stringify(ref))throw Error("mismatch");
   const u=c.find(Boolean)?.[0]??null, v=short(w);
   if(v!==null&&(u===null||u>v))throw Error("bad witness");
   full+=u!==null;shortCount+=v!==null;earlier+=(u!==null&&v!==null&&u<v);newFound+=(u!==null&&v===null);max=Math.max(max,m);
 }
 return {words:W.length,full,short:shortCount,earlier,new_found:newFound,max_pairs_held:max};
}
const one0=Array.from({length:4096},(_,x)=>Array.from({length:12},(_,i)=>bit(x,11-i)));
const one1=Array.from({length:512},()=>Array.from({length:48},next));
console.log(JSON.stringify({grammar_states:ids.length,possible_masks:states.size,exhaustive_12:suite(one0),seeded_48:suite(one1)},null,2));