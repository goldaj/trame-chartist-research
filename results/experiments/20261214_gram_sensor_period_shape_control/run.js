function policy(wn,wh,fixed=false,kind){
const std=[[-2,-1],[-1,0,1],[1,2]], hi=[[-2,-1,-1],[0,1],[1,2]],lo=[[-2,-1],[-1,0],[1,1,2]], N=6, T=4, AL=7, SZ=19;
const initial=Array(SZ).fill(0);initial[3]=1;
function part(p,i){
 if(/^[AB]{6}$/.test(kind))return kind[i]==='A'?hi:lo;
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

const E=solve(initial,0,2).r;
const bins=new Map(),sample=Array(N).fill(0);
for(let n=0;n<7**N;n++){
 let p=initial,b=2,k=0,z=0,label=0;
 for(let i=0;i<N;i++){
  const vals=part(p,i);const {k:c,j,q}=vals.flatMap((v,k)=>v.map((q,j)=>({k,j,q})))[Math.floor(n/7**i)%7];
  const act=fixed?i<2:solve(p,i,b).a[c];
  if(act){b--;sample[i]++;}
  p=transition(p,i,act?[q]:vals[c]);
  k=(k<<4)|(c*4+(act?j+1:0));
  if(!label){z+=q;if(Math.abs(z)>=T)label=i+1+(z<0?6:0);}
 }
 if(b)throw Error('wrong budget');
 let v=bins.get(k);
 if(!v){v=new Uint32Array(13);bins.set(k,v);}
 v[label]++;
}
let cert=[0,0],total=[0,0],e=0;
for(const a of bins.values()){
 const n=a.reduce((s,j)=>s+j,0);total[0]+=a[0];total[1]+=n-a[0];
 if(a.filter(Boolean).length===1){const j=a[0]>0?0:1;cert[j]+=n;}
 for(const j of a)if(j)e+=j*Math.log2(n/j);
}
if(total[0]!==70103||total[1]!==47546)throw Error('pre-specified prevalence mismatch');
if(!fixed&&(wn*cert[0]+wh*cert[1]!==E[0]||Math.abs(e-E[1])>1e-6))throw Error('replay mismatch');
return {kind,fixed,weights:[wn,wh],total,cert,recall:cert.map((v,i)=>v/total[i]),balanced:cert.reduce((s,v,i)=>s+v/total[i],0)/2,entropy:e/(total[0]+total[1]),sample}
}
for(const kind of ['ABABAB','BABABA','AAABBB','BBBAAA','AABBAB','BBAABA'])console.log(JSON.stringify(policy(0,1,false,kind)));
