function normalize(raw){let windows=[];for(let w of raw.windows)for(let mode of ["FIX","ONLINE"]){let m=mode==="FIX"?"vsCOUNT":"vsONLINECOUNT",b=w.results.find(r=>r.name==="COUNT-"+mode),ex=w.results.find(r=>r.name==="EXCLUSIVE-"+mode),g=w.results.filter(r=>["SIGN-"+mode,"TYPE-"+mode,"JOINT-"+mode].includes(r.name)),or=w.results.find(r=>r.name==="ORACLE-"+mode);windows.push({name:w.asset+" "+w.lo+" "+mode,classes:w.classes,results:[{...b,name:"BASE",vsLAST:b[m]},{...ex,name:"EXCLUSIVE",vsLAST:ex[m]},...g.map(r=>({...r,vsLAST:r[m]})),{...or,name:"ORACLE-CANDIDATE",vsLAST:or[m]}]})}return {windows}}
function run(raw){
const A=(x,m)=>{if(!x)throw Error(m)};
function maxsum(n,counts,weights,high){let j=weights[0]>weights[1]?0:1;if(!high)j=1-j;let a=Math.min(n,counts[j]),b=n-a;return b>counts[1-j]?null:a*weights[j]+b*weights[1-j]}
function best(k,r,R,H,W){let a=maxsum(r,R,W,true),b=maxsum(k-r,H,W,false);return a===null||b===null||r<0||r>k?null:a-b}
let fixtures=0;for(let r0=0;r0<=2;r0++)for(let r1=0;r1<=2;r1++)for(let h0=0;h0<=2;h0++)for(let h1=0;h1<=2;h1++){
let R=[r0,r1],H=[h0,h1],W=[3,5];for(let k=0;k<=r0+r1+h0+h1;k++)for(let r=0;r<=k;r++){
let v=[];for(let a=0;a<=r0;a++)for(let b=0;b<=r1;b++)for(let c=0;c<=h0;c++)for(let d=0;d<=h1;d++)if(a+b===r&&a+b+c+d===k)v.push(3*(a-c)+5*(b-d));
A(best(k,r,R,H,W)===(v.length?Math.max(...v):null),"fixture");fixtures++}}
let out=[];for(let w of normalize(raw).windows){let [n0,n1]=w.classes,N=n0+n1,den=2*n0*n1,W=[n1,n0],ref=w.results[0],base=Math.round(ref.ba*den),rawCorrect=Math.round(ref.raw*N),correct0=(base-rawCorrect*n0)/(n1-n0),correct1=rawCorrect-correct0;A(Number.isInteger(correct0)&&Number.isInteger(correct1)&&correct0>=0&&correct1>=0&&correct0<=n0&&correct1<=n1,"base check");
let needed=Math.ceil(3*den/5)-base,ex=w.results.find(r=>r.name==="EXCLUSIVE"),R=ex.vsLAST.repairs,H=ex.vsLAST.harms,K=ex.vsLAST.flips;A(K===R[0]+R[1]+H[0]+H[1],"budget");
let frontier=[];for(let k=0;k<=K;k++){let minR=null,maxG=null;for(let r=0;r<=k;r++){let g=best(k,r,R,H,W);if(g===null)continue;if(maxG===null||g>maxG)maxG=g;if(minR===null&&g>=needed)minR=r}frontier.push({k,minR,precision:minR!==null&&k?minR/k:null,maxBA:maxG===null?null:(base+maxG)/den})}
let feasible=frontier.filter(x=>x.minR!==null),min=feasible[0],max=feasible.at(-1),minimumPrecision=feasible.reduce((a,b)=>a.precision<b.precision?a:b);let rows=w.results.filter(r=>r.causal||r.name==="ORACLE-CANDIDATE").map(r=>{let k=r.vsLAST.flips,rs=r.vsLAST.repairs.reduce((a,b)=>a+b,0),hs=r.vsLAST.harms.reduce((a,b)=>a+b,0);A(k===rs+hs,"counts");return {name:r.name,k,repairs:rs,harms:hs,actualPrecision:k?rs/k:null,requiredAtK:frontier[k].minR,maxAtK:frontier[k].maxBA}});
let allG=R[0]*W[0]+R[1]*W[1]-H[0]*W[0]-H[1]*W[1];out.push({name:w.name,N0:n0,N1:n1,baseNumerator:base,den,needed,R,H,K,min,max,minimumPrecision,uniformRandomExpectedGainPerSelection:allG/K/den,rows,frontier})}
return {fixtures,windows:out}
}
if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(run(JSON.parse(require("fs").readFileSync(process.argv[2],"utf8"))),null,2));
