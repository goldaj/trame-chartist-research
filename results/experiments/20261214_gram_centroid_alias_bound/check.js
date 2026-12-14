function cap(N){
 let st=new Map([['0,0',{p:0,side:0,z:0,w:[]}]]);
 for(let j=1;j<=N;j++){
  const nx=new Map();
  for(const a of st.values())for(const h of [-2,-1,1,2]){
   const p=a.p+h;
   if(j===N){if(p!==0||a.side!==1)continue}
   else if(!p||j===1&&p<0||a.side===1&&p>0)continue;
   const side=Number(a.side===1||p<0), z=a.z+(2*j-N)*p, key=[p,side].join(',');
   if(!nx.has(key)||nx.get(key).z<z)nx.set(key,{p,side,z,w:[...a.w,h]});
  }
  st=nx;
 }
 const r=st.get('0,1'); if(!r)throw Error('missing');
 let p=0, m=0, t=0, prev=1;
 for(let j=1;j<=N;j++){p+=r.w[j-1];if(j<N&&!p)throw Error('early close');if(p&&Math.sign(p)!==prev){t++;prev=Math.sign(p);}m+=(2*j-N)*p}
 if(p!==0||t!==1||m!==r.z)throw Error('replay');
 return {N,z:r.z,w:r.w};
}
const a=Array.from({length:29},(_,i)=>cap(i+4));
if(a.some(r=>r.N<=8&&r.z>=0))throw Error('short fixture mismatch');
function exactZero(N){
 let st=new Map([['0,0,0',{p:0,side:0,z:0,w:[]}]]);
 for(let j=1;j<=N;j++){
  const nx=new Map();
  for(const a of st.values())for(const h of [-2,-1,1,2]){
   const p=a.p+h;
   if(j===N){if(p!==0||a.side!==1)continue}
   else if(!p||j===1&&p<0||a.side===1&&p>0)continue;
   const side=Number(a.side===1||p<0), z=a.z+(2*j-N)*p, key=[p,side,z].join(',');
   if(!nx.has(key))nx.set(key,{p,side,z,w:[...a.w,h]});
  }
  st=nx;
 }
 return st.get('0,1,0')?.w??null;
}
let first_zero=null;
for(const r of a){if(r.z<0)continue;const w=exactZero(r.N);if(w){first_zero={N:r.N,w};break}}
console.log(JSON.stringify({all:a.map(r=>[r.N,r.z]),first_zero,first_positive:a.find(r=>r.z>0)??null}));