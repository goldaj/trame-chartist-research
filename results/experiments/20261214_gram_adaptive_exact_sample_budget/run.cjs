const vals=[[-2,-1],[-1,0,1],[1,2]],opts=vals.flatMap((v,k)=>v.map((q,j)=>({k,j,q}))),N=6,T=4;
const all=[new Map(),new Map(),new Map(),new Map()];
const used=all.map(()=>Array(N).fill(0));
const fixed=[[0,1],[4,5],[2,4]];
for(let k=0;k<7**N;k++){
 const w=Array.from({length:N},(_,i)=>opts[Math.floor(k/7**i)%7]);
 let s=0,lab=0;
 for(let i=0;i<N;i++){s+=w[i].q;if(Math.abs(s)>=T){lab=i+1+(s<0?N:0);break;}}
 for(let m=0;m<all.length;m++){
   let l=0,h=0,credit=2,key=0;
   for(let i=0;i<N;i++){
     const x=w[i],c=vals[x.k],lo=l+c[0],hi=h+c[c.length-1];
     const touch=((lo<=-T||hi>=T) && (lo<T&&hi>-T));
     const buy=m<3?fixed[m].includes(i):(credit>0&&(credit===N-i||touch));
     if(buy){credit--;used[m][i]++;l+=x.q;h+=x.q;}else{l=lo;h=hi;}
     key=(key<<4)|(x.k*4+(buy?1+x.j:0));
   }
   if(credit!==0)throw Error('budget mismatch');
   let a=all[m].get(key);
   if(!a){a=new Uint32Array(2*N+1);all[m].set(key,a);}
   a[lab]++;
 }
}
const out={total:7**N,arms:{}};
for(const [m,name] of ['first_two','last_two','split','adaptive'].entries()){
 let c={distinct:all[m].size,cert_rank:0,cert_sign:0,cert_presence:0,rank_entropy:0,sign_presence_entropy:0,used:used[m]};
 for(const a of all[m].values()){
   let total=a.reduce((s,n)=>s+n,0), sign=[a[0],0,0], nonzero=0;
   for(let j=0;j<a.length;j++)if(a[j]){
      nonzero++;if(j)sign[j<=N?1:2]+=a[j];
      c.rank_entropy+=a[j]*Math.log2(total/a[j])/(7**N);
   }
   for(const z of sign)if(z)c.sign_presence_entropy+=z*Math.log2(total/z)/(7**N);
   if(nonzero===1)c.cert_rank+=total;
   if(sign.filter(Boolean).length===1)c.cert_sign+=total;
   if(sign[0]===0||sign[0]===total)c.cert_presence+=total;
 }
 out.arms[name]=c;
}
console.log(JSON.stringify(out,null,2));
