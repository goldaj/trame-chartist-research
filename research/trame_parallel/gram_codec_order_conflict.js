/* node research/trame_parallel/gram_codec_order_conflict.js : fixtures only */
const W=10;
function prob(s,k){
 const mem=Array.from({length:1<<k},()=>[0n,0n]);
 let n=1n,d=1n;
 for(let i=2;i<s.length;i++){
  const a=mem[parseInt(s.slice(i-k,i),2)],j=Number(s[i]);
  n*=a[j]+1n;d*=a[0]+a[1]+2n;a[j]++;
 }
 return [n,d,mem];
}
function fact(n){let a=1n;for(let i=2n;i<=n;i++)a*=i;return a}
function check(p){const [n,d,ms]=p;
 let a=1n,b=1n;
 for(const [x,y] of ms){a*=fact(x)*fact(y);b*=fact(x+y+1n);}
 if(a*d!==b*n)throw Error("factorial mismatch");
}
function sign(s,verify=false){
 const u=prob(s,1),v=prob(s,2);
 if(verify){check(u);check(v)}
 const r=v[0]*u[1]-u[0]*v[1];
 return Number(r>0n)-Number(r<0n);
}
function front(s,verify=false){
 let seen=false,c=0;
 for(let n=3;n<=s.length;n++){
  const p=s.slice(0,n),a=sign(p,verify),b=sign([...p].reverse().join(""),verify);c++;
  if(seen&&a*b<0)return {n,a,b,c};
  if(a===b&&a!==0)seen=true;
 }
 return {n:0,a:0,b:0,c};
}
function audit(){
 const counts=Array(W+1).fill(0),patterns=new Map();let witness=null,rev=0,checks=0;
 for(let id=0;id<2**W;id++){
  const s=id.toString(2).padStart(W,"0"),q=front(s,true);
  checks+=q.c*4;counts[q.n]++;rev+=+(q.n!==front([...s].reverse().join("")).n);
  const key=s.match(/1/g)?.length||0;
  if(!patterns.has(key))patterns.set(key,[null,null]);
  const g=patterns.get(key);g[+(q.n>0)]??={s,q};
  if(!witness&&g[0]&&g[1])witness={key,control:g[0],cut:g[1]};
 }
 return {W,checks,words:2**W,counts,rev,witness};
}
if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(audit(),null,2));
