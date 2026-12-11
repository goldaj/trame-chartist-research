// GRAM: pairwise-agreement and summed ranks lead to different unique winners.
const W=7,P=[[0,1,2],[0,2,1],[1,0,2],[1,2,0],[2,0,1],[2,1,0]];
const cache=new Map();
function vote(counts){
 const hash=counts.join('');if(cache.has(hash))return cache.get(hash);
 const p=Array.from({length:3},()=>[0,0,0]),rank=Array.from({length:3},()=>[0,0,0]),b=[0,0,0];
 for(let k=0;k<6;k++)if(counts[k]){const r=P[k],n=counts[k];
   for(let i=0;i<3;i++){rank[r[i]][i]+=n;b[r[i]]+=(2-i)*n;for(let j=i+1;j<3;j++)p[r[i]][r[j]]+=n}
 }
 const score=P.map(r=>p[r[0]][r[1]]+p[r[0]][r[2]]+p[r[1]][r[2]]);
 const bm=Math.max(...b),km=Math.max(...score);
 const B=b.reduce((m,x,i)=>m|(x===bm?(1<<i):0),0),K=score.reduce((m,x,i)=>m|(x===km?(1<<P[i][0]):0),0);
 const out={B,K,rank,p};cache.set(hash,out);return out;
}
const one=x=>x!==0&&!(x&(x-1));
function cut(w){
 const c=Array(6).fill(0);let r=vote(c),out=[];
 for(let n=1;n<=w.length;n++){
  c[Number(w[n-1])]++;const t=vote(c),good=n>=4&&one(r.B)&&r.B===r.K&&one(t.B)&&one(t.K)&&t.B!==t.K;
  out[n]=t;
  if(good)return [n,out];
  r=t
 }
 return [0,out];
}
function audit(){
 let bins={},rows={},change=0,witness=null;
 for(let i=0;i<6**W;i++){
    const w=i.toString(6).padStart(W,'0'), [n,O]=cut(w);
    bins[n]=(bins[n]??0)+1;
    if(n){const p=w.slice(0,n);for(let z of ['000','222','555'])if(cut((p+z).slice(0,W))[0]!==n)change++}
    for(let k=4;k<=W&&!witness;k++){
       if(n&&n<k)break;
       const t=O[k],z=w.slice(0,k), key=[k,z.at(-1),...t.rank.flat()].join(',');
       let r={w:z,close:n===k,B:t.B,K:t.K,ranks:t.rank,pairs:t.p};
       if(rows[key]&&rows[key].close!==r.close&&rows[key].K!==r.K)witness=[rows[key],r];
       rows[key]=r;
    }
 }
 if(!witness||change)throw Error('failed synthetic preconditions');
 return {fixtures:6**W,bins,witness,change};
}
if(typeof require!=='undefined'&&typeof module!=='undefined'&&require.main===module)console.log(JSON.stringify(audit(),null,2));
