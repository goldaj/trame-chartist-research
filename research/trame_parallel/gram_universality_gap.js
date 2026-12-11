/* node research/trame_parallel/gram_universality_gap.js : fixtures only */
const W=10;
function arch(s){let m=0,u=0;for(const x of s){m|=1<<Number(x);if(m===3){u++;m=0}}return u}
function brute(s){
 let f=0,u=0;
 for(let l=1;l<=s.length;l++){
  let h=true,p=true;
  for(let n=0;n<2**l;n++){
   const k=n.toString(2).padStart(l,"0");
   h&&=s.includes(k);
   let j=0;for(const c of s)if(k[j]===c)j++;
   p&&=j===l;
  }
  if(h)f=l;if(p)u=l;
  if(!h&&!p)break;
 }
 return [f,u];
}
function fast(s){
 let factors=0;for(let l=1;(2**l)+l-1<=s.length;l++){
  const v=new Set();
  for(let i=0;i+l<=s.length;i++)v.add(s.slice(i,i+l));
  if(v.size<2**l)break;
  factors=l;
 }
 return [factors,arch(s)];
}
function front(s,f){
 let same=false;
 for(let n=1;n<=s.length;n++){
  const [a,b]=f(s.slice(0,n));if(same&&a>=1&&b-a>=2)return [n,a,b];
  same||=a===b&&a>=1;
 }
 return [0,0,0];
}
function audit(){
 const counts=Array(W+1).fill(0),patterns=new Map();let witness=null,rev=0,checks=0;
 for(let id=0;id<2**W;id++){
  const s=id.toString(2).padStart(W,"0");
  const t=(p)=>{const a=fast(p),b=brute(p);checks++;if(String(a)!==String(b))throw Error("universality mismatch");return a};
  const q=front(s,t);
  counts[q[0]]++;rev+=+(q[0]!==front([...s].reverse().join(""),fast)[0]);
  const key=s.match(/1/g)?.length||0;
  if(!patterns.has(key))patterns.set(key,[null,null]);
  const g=patterns.get(key);g[+(q[0]>0)]??={s,q};
  if(!witness&&g[0]&&g[1])witness={key,control:g[0],cut:g[1]};
 }
 if(!witness)throw Error("no meaningful collision");
 return {W,checks,words:2**W,counts,rev,witness};
}
if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(audit(),null,2));
