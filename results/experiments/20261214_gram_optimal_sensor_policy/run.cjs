const vals=[[-2,-1],[-1,0,1],[1,2]],opts=vals.flatMap((v,k)=>v.map((q,j)=>({k,j,q}))), N=6, T=4, AL=7, SZ=19;
const initial=Array(SZ).fill(0);initial[3]=1;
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
 return [a.filter(Boolean).length===1?size:0,a.reduce((s,y)=>s+(y?y*Math.log2(size/y):0),0)];
}
const key=(p,i,b)=>[i,b,...p].join(',');
const memo=new Map();
function add(x,y){return [x[0]+y[0],x[1]+y[1]];}
function solve(p,i,b){
 if(i===N){if(b!==0)throw Error('unused budget');return {r:outcome(p),a:[]};}
 const k=key(p,i,b);
 if(memo.has(k))return memo.get(k);
 let total=[0,0],a=[];
 for(const ev of vals){
   const opt=b<N-i?solve(transition(p,i,ev),i+1,b).r:null;
   const buy=b>0?ev.reduce((s,v)=>add(s,solve(transition(p,i,[v]),i+1,b-1).r),[0,0]):null;
   const choose=buy!==null&&(opt===null||buy[0]>opt[0]||(buy[0]===opt[0]&&buy[1]<opt[1]-1e-10));
   total=add(total,choose?buy:opt);a.push(choose);
 }
 const answer={r:total,a};memo.set(k,answer);return answer;
}
const expected=solve(initial,0,2).r, obs=new Map(), samples=Array(N).fill(0);
for(let n=0;n<7**N;n++){
 let p=initial,b=2,k=0,z=0,label=0;
 for(let i=0;i<N;i++){
   const {k:c,j,q}=opts[Math.floor(n/7**i)%7];
   const act=solve(p,i,b).a[c];
   if(act){b--;samples[i]++;}
   p=transition(p,i,act?[q]:vals[c]);
   k=(k<<4)|(c*4+(act?j+1:0));
   if(!label){z+=q;if(Math.abs(z)>=4)label=i+1+(z<0?6:0);}
 }
 if(b)throw Error('budget mismatch');
 let c=obs.get(k);
 if(!c){c=Array(13).fill(0);obs.set(k,c);}
 c[label]++;
}
let tally=0,e=0;
for(const a of obs.values()){
   const n=a.reduce((s,k)=>s+k,0);
   if(a.filter(Boolean).length===1)tally+=n;
   e+=a.reduce((s,y)=>s+(y?y*Math.log2(n/y):0),0);
}
if(tally!==expected[0]||Math.abs(e-expected[1])>1e-6)throw Error('replay mismatch');
console.log(JSON.stringify({total:7**N,states:memo.size,certified:tally,fraction:tally/(7**N),conditional_entropy:e/(7**N),exact_samples:samples,first_decision_by_coarse_symbol:solve(initial,0,2).a},null,2));
