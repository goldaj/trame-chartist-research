/* node research/trame_parallel/valid_codec_endpoint_factor.js : fixtures only */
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
 let checks=0,closures=0,tie=0,strict=0;const pairs={};
 function ratio(s){const a=prob(s,2),b=prob(s,1);return [a[0]*b[1],a[1]*b[0]]}
 for(let k=0;k<2**W;k++){
  const w=k.toString(2).padStart(W,"0"),cur=front(w);
  for(let n=3;n<=W;n++){
   const s=w.slice(0,n),r=[...s].reverse().join(""),C={"00":0n,"01":0n,"10":0n,"11":0n};
   for(let i=0;i<n-1;i++)C[s.slice(i,i+2)]++;
   const f=C[s.slice(0,2)],l=C[s.slice(-2)],A=f*(l+1n),B=l*(f+1n);
   const p=ratio(s),q=ratio(r);
   if(p[0]*q[1]*B!==p[1]*q[0]*A)throw Error("endpoint factor mismatch");
   checks++;tie+=+(f===l);
   const a=p[0]-p[1],b=q[0]-q[1];
   if(a*b<0n){strict++;if((a>0n)!==(f>l))throw Error("orientation");}
   if(n===cur.n){
    closures++;const k=[Number(f),Number(l)].join(",");pairs[k]=(pairs[k]||0)+1;
   }
  }
 }
 if(closures!==168)throw Error("fixture count");
 return {checks,closures,tie,strict,pairs};
}
if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(audit(),null,2));
