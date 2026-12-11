/* node research/trame_parallel/gram_crossing_debt.js : fixtures only */
const W=8;
function polygon(w){
 const n=w.length, A=Array.from({length:n+1},()=>Array(n+1).fill(0));
 for(let i=0;i<=n;i++)A[i][i]=1;
 for(let l=2;l<=n;l+=2)for(let i=0;i+l<=n;i++)for(let k=i+1;k<i+l;k+=2){
  if((w[i]^1)===w[k])A[i][i+l]+=A[i+1][k]*A[k+1][i+l];
 }
 return A[0][n];
}
function exhaustive(w){
 const edges=[];let total=0,straight=0;
 function step(left){
  if(!left.length){
   total++;
   for(let i=0;i<edges.length;i++)for(let j=i+1;j<edges.length;j++){
    const [a,b]=edges[i],[c,d]=edges[j];if(a<c&&c<b&&b<d)return;
   }
   straight++;return;
  }
  for(let i=1;i<left.length;i++)if((w[left[0]]^1)===w[left[i]]){
   edges.push([left[0],left[i]]);
   step(left.slice(1,i).concat(left.slice(i+1)));
   edges.pop();
  }
 }
 step(w.map((_,i)=>i));return {total,straight};
}
function factorial(n){let a=1;for(let i=2;i<=n;i++)a*=i;return a}
function flat(w){
 const a=[0,0,0,0];for(const x of w)a[x]++;
 return a[0]===a[1]&&a[2]===a[3]?factorial(a[0])*factorial(a[2]):0;
}
function audit(){
 const table=new Map();
 let prefixChecks=0,unavoidable=0;
 for(let n=2;n<=W;n+=2)for(let k=0;k<4**n;k++){
  const w=Array.from({length:n},(_,i)=>(k>>2*i)&3);
  const c=polygon(w),f=flat(w),e=exhaustive(w);
  if(c!==e.straight||f!==e.total)throw Error("count mismatch");
  table.set(w.join(""),[f,c]);prefixChecks++;if(f&&!c)unavoidable++;
 }
 function first(s){let was=false;for(let k=2;k<=s.length;k+=2){
  const [f,c]=table.get(s.slice(0,k));
  if(f>0&&!c&&was)return k;
  if(c>0)was=true;
 }return 0}
 const counts=Array(W+1).fill(0);let permDiff=0,witness=null;
 for(let k=0;k<4**W;k++){
  const w=Array.from({length:W},(_,i)=>(k>>2*i)&3),s=w.join(""),v=w.slice().reverse().join("");
  const q=first(s),r=first(v);counts[q]++;
  if(q!==r){permDiff++;if(q&&!witness)witness={s,v,q,r}}
 }
 if(first("010213")!==6||first("010231")!==0)throw Error("witness mismatch");
 return {W,prefixChecks,unavoidable,counts,permDiff,witness,positive:"010213",negative:"010231"};
}
if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(audit(),null,2));
