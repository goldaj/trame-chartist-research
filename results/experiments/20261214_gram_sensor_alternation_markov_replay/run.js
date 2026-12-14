function policy(wn,wh,fixed=false,kind){
const std=[[-2,-1],[-1,0,1],[1,2]], hi=[[-2,-1,-1],[0,1],[1,2]],lo=[[-2,-1],[-1,0],[1,1,2]], N=6, T=4, AL=7, SZ=19;
const initial=Array(SZ).fill(0);initial[3]=1;
function part(p,i){
 if(kind==='static')return std;
 if(kind==='alternate')return i%2?lo:hi;
 if(kind==='reverse_phase')return i%2?hi:lo;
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
const laws=['iid','persistence','reversal','switch'];
const stat=laws.map(()=>({total:[0,0],cert:[0,0]}));
for(let n=0;n<7**N;n++){
 let p=initial,b=2,z=0,label=0,last=0,w=[1,1,1,1];
 for(let i=0;i<N;i++){
  const ev=part(p,i);const {k:c,j,q}=ev.flatMap((v,k)=>v.map((q,j)=>({k,j,q})))[Math.floor(n/7**i)%7];
  const act=solve(p,i,b).a[c];
  if(act)b--;
  p=transition(p,i,act?[q]:ev[c]);
  const sg=Math.sign(q);
   if(sg&&last===sg)w[1]*=3;
   if(sg&&last===-sg)w[2]*=3;
   if(sg===(i<3?1:-1))w[3]*=3;
   if(sg)last=sg;
  if(!label){z+=q;if(Math.abs(z)>=T)label=i+1+(z<0?6:0);}
 }
 if(b)throw Error('wrong budget');
 const exact=outcome(p)[1]===0;
 for(let d=0;d<4;d++){
  stat[d].total[+!!label]+=w[d];
  if(exact)stat[d].cert[+!!label]+=w[d];
 }
}
if(stat[0].total[1]!==47546)throw Error('wrong support');
return {kind,stat:stat.map(x=>({...x,recall:x.cert.map((v,i)=>v/x.total[i])}))}
}
for(const kind of ['static','alternate','reverse_phase','state'])console.log(JSON.stringify(policy(0,1,false,kind)));
