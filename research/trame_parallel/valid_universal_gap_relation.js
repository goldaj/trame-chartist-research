/* node research/trame_parallel/valid_universal_gap_relation.js : fixtures only */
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
 let checks=0,closures=0,seenPairs={};
 for(let k=0;k<2**W;k++){
  const s=k.toString(2).padStart(W,"0"),q=front(s,fast);
  let simple=0,oldF=0,oldU=0;
  for(let n=1;n<=W;n++){
   const [F,U]=fast(s.slice(0,n));checks++;
   if(F<oldF||U<oldU||U>oldU+1)throw Error("monotonicity");
   oldF=F;oldU=U;
   if(!simple&&U-F>=2){simple=n;if(U-F!==2)throw Error("overshoot")}
  }
  if(simple!==q[0])throw Error("guard mismatch");
  if(simple){closures++;const p=q.slice(1).join(",");seenPairs[p]=(seenPairs[p]||0)+1}
 }
 return {checks,closures,seenPairs};
}
if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(audit(),null,2));
