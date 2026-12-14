function policy(wn,wh,fixed=false,kind){
const std=[[-2,-1],[-1,0,1],[1,2]], hi=[[-2,-1,-1],[0,1],[1,2]],lo=[[-2,-1],[-1,0],[1,1,2]], N=6, T=4, AL=7, SZ=19;
const initial=Array(SZ).fill(0);initial[3]=1;
function part(p,i){
 if(kind==='static')return std;
 if(kind==='alternate')return i%2?lo:hi;
 const g=p.slice(0,7).reduce((s,w,k)=>s+w*(k-3),0);
 return g>0?hi:g<0?lo:std;
}
function transition(p,i,ev){
 let n=Array(SZ).fill(0);
 for(const dx of ev)for(let k=0;k<p.length;k++)if(p[k]){
    if(k>=AL)n[k]+=p[k];
    else{
      const v=k-3+dx;const s=Math.abs(v)>=T?7+i+(v<0?6:0):v+3;
      n[s]+=p[k];
    }
 }
 return n;
}
function outcome(p){
 let no=p.slice(0,7).reduce((s,w)=>s+w,0), a=[no,...p.slice(7)], size=a.reduce((s,w)=>s+w,0);
 return [a.filter(Boolean).length===1?((no>0?wn:wh)*size):0,a.reduce((s,y)=>s+(y?y*Math.log2(size/y):0),0)];
}
const key=(p,i,b)=>[i,b,...p].join(',');
const memo=new Map();
function add(x,y){return [x[0]+y[0],x[1]+y[1]];}
function solve(p,i,b){
 if(i===N){if(b!==0)throw Error('unused budget');return {r:outcome(p),a:[]};}
 const k=key(p,i,b);
 if(memo.has(k))return memo.get(k);
 let total=[0,0],a=[];
 for(const ev of part(p,i)){
   const opt=b<N-i?solve(transition(p,i,ev),i+1,b).r:null;
   const buy=b>0?ev.reduce((s,v)=>add(s,solve(transition(p,i,[v]),i+1,b-1).r),[0,0]):null;
   const choose=buy!==null&&(opt===null||buy[0]>opt[0]||(buy[0]===opt[0]&&buy[1]<opt[1]-1e-10));
   total=add(total,choose?buy:opt);a.push(choose);
 }
 const answer={r:total,a};memo.set(k,answer);return answer;
}

solve(initial,0,2);
const groups=new Map();
for(let n=0;n<7**N;n++){
 let p=initial,b=2,k=0,z=0,label=0,rt=0,hit=-1;
 for(let i=0;i<N;i++){
  const ev=part(p,i);const {k:c,j,q}=ev.flatMap((v,k)=>v.map((q,j)=>({k,j,q})))[Math.floor(n/7**i)%7];
  const act=solve(p,i,b).a[c];
  if(act)b--;
  p=transition(p,i,act?[q]:ev[c]);
  k=(k<<4)|(c*4+(act?j+1:0));
  z+=q;
  if(!label&&Math.abs(z)>=T){label=i+1+(z<0?6:0);hit=i;}
  if(label&&i>hit&&!rt&&Math.abs(z)<=1)rt=i+1;
 }
 if(b)throw Error('wrong budget');
 if(!groups.has(k))groups.set(k,new Map());
 const g=groups.get(k);
 const full=label*7+rt;
 g.set(full,(g.get(full)||0)+1);
}
let n=0,hitN=0,retN=0,hitCert=0,fullCert=0,fullCertCross=0,retCert=0;
for(const g of groups.values()){
 const labels=new Set([...g.keys()].map(q=>Math.floor(q/7)));
 for(const [code,w] of g){
   n+=w;const hit=code>=7,rt=(code%7)!==0;
   if(hit){hitN+=w;if(labels.size===1)hitCert+=w;}
   if(rt)retN+=w;
   if(g.size===1){fullCert+=w;if(hit)fullCertCross+=w;if(rt)retCert+=w;}
 }
}
if(n!==7**N||hitN!==47546)throw Error('support mismatch');
return {kind,n,hitN,retN,hitCert,fullCert,fullCertCross,retCert}
}
for(const kind of ['static','alternate'])console.log(JSON.stringify(policy(0,1,false,kind)));
