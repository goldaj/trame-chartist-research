const L=[-1,0,1];
const choose=(n,k)=>{let r=1n;for(let i=1;i<=k;i++)r=r*BigInt(n+1-i)/BigInt(i);return r;};
const ways=c=>choose(c[0]+c[1]+c[2],c[0])*choose(c[1]+c[2],c[1]);
function dist(hist,last,h){
  const n=hist.reduce((q,x)=>q+x,0), first=hist.slice();
  first[last]--;if(first[last]<0)throw Error("impossible endpoint");
  let memo=new Map;
  const total=hist[2]-hist[0];
  function walk(c){
    const key=c.join("/");if(memo.has(key))return memo.get(key);
    const m=c.reduce((x,v)=>x+v,0), t=n-m, votes=total-L[last]-(c[2]-c[0]);
    const d=Array(n+1).fill(0n);
    if(m===0){
      d[L[last]*(votes+L[last])<=-h?n:0]=1n;
    }else{
      for(let j=0;j<3;j++){
        if(!c[j])continue;
        const s=L[j], k=c.slice();k[j]--;
        if(s*(votes+s)<=-h)d[t]+=ways(k);
        else walk(k).forEach((x,i)=>d[i]+=x);
      }
    }
    memo.set(key,d);return d;
  }
  const d=walk(first);
  if(d.reduce((a,b)=>a+b,0n)!==ways(first))throw Error("incorrect mass");
  return d;
}
function event(w,h){
  let s=0;for(let i=0;i<w.length;i++){s+=L[w[i]];if(L[w[i]]*s<=-h)return i+1;}
  return 0;
}
const groups=new Map;
for(let a=0;a<3**8;a++){
  let b=a,w=[],c=[0,0,0];
  for(let i=0;i<8;i++){const j=b%3;b=Math.floor(b/3);w.push(j);c[j]++;}
  const last=w.at(-1),key=[...c,last].join("/");
  if(!groups.has(key))groups.set(key,[c,last,Array(9).fill(0n)]);
  groups.get(key)[2][event(w,2)]++;
}
for(const [c,last,d] of groups.values())if(dist(c,last,2).some((x,i)=>x!==d[i]))throw Error("different enumeration");
if(event([...Array(12).fill(2),...Array(12).fill(0)],6)===event(Array.from({length:24},(_,j)=>j%2?0:2),6))throw Error("control collision");
const samples=[[[12,0,12],0],[[5,0,19],2],[[0,0,24],2]].map(([c,last])=>{
 const d=dist(c,last,6);const n=d.reduce((a,b)=>a+b,0n);
 return {c,last:L[last],total:Number(n),events:Number(n-d[0]),rate:Number(n-d[0])/Number(n),firsts:d.map((x,i)=>x&&i?i:0).filter(Boolean)};
});
console.log(JSON.stringify({exhaustive_words:3**8,exhaustive_groups:groups.size,samples},null,2));
