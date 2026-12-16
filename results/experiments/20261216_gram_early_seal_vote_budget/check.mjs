const n=10, hit=[Array(11).fill(0),Array(11).fill(0)], seen=[0,0], p={6:0,8:0},bad={naiveMissing:0,correctMissing:0};let N=0;
function cert(s,r){const a=Math.sign(s-r),b=Math.sign(s+r);return a===b?a:null;}
if(cert(0,1)!==null||cert(2,1)!==1||cert(0,0)!==0)throw Error("fixture");
function run(xs){
 N++;const y=Math.sign(xs.reduce((x,v)=>x+v,0));
 for(const missing of [0,1]){
  let s=0,sealed=false,optimistic=false;
  for(let j=1;j<=n;j++){
   if(!(missing&&j===4))s+=xs[j-1];
   const k=cert(s,n-j+(missing&&j>=4?1:0));
   if(!sealed&&k!==null){sealed=true;hit[missing][j]++;if(k!==y)bad.correctMissing++;}
   if(missing&&!optimistic){
    const falseCert=cert(s,n-j);
    if(falseCert!==null){optimistic=true;bad.naiveMissing+=+(falseCert!==y);}
   }
   if(!missing&&j in p)p[j]+=+(Math.sign(s)!==y);
  }
  seen[missing]+=+sealed;
 }
}
function go(a=[]){if(a.length===n){run(a);return;}for(const x of [-1,0,1])go([...a,x]);}
go();
if(seen[0]!==N||bad.correctMissing)throw Error("false real certificate");
const out={N,hit,seen,p,bad,meanTicksSaved:hit.map(r=>r.reduce((s,v,j)=>s+v*(n-j),0)/N)};
console.log(JSON.stringify(out,null,2));
