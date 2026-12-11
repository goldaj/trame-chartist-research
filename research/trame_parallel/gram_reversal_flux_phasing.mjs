function diff(w,k){
 const c=Object.create(null);for(let i=0;i+k<=w.length;i++){let p=w.slice(i,i+k);c[p]=(c[p]||0)+1;}
 let asym=0,ch=[];for(let p of Object.keys(c)){let q=[...p].reverse().join('');let a=(c[p]||0)-(c[q]||0);if(a>0){asym+=a;ch.push([p,q,a]);}}
 return {asym,ch};
}
function scan(w){
 for(let n=6;n<=w.length;n++){let p=w.slice(0,n);if(p.slice(0,3)!==p.slice(-3))continue;
 let a=diff(p,2),b=diff(p,3),c=diff(p,4);if(!a.asym&&!b.asym&&c.asym)return {n,p,c};}
 return null;
}
function audit(){
 let n=12,flux={},phase={},distinct={},match=0,examples={};
 for(let i=0;i<2**n;i++){
  const w=i.toString(2).padStart(n,'0'),f=scan(w);if(!f)continue;
  const c=f.c.ch.map(([x,y,a])=>x+':'+y+':'+a).sort().join(';');
  const xs=f.c.ch.map(([x])=>f.p.indexOf(x)).sort((a,b)=>a-b);
  const a=xs[0],m=xs.reduce((a,b)=>a+b,0),b=xs.at(-1)-a;
  const sign=(f.c.ch.find(x=>x[0]==='0011')?.[2]||0)-(f.c.ch.find(x=>x[0]==='1100')?.[2]||0);
  flux[c]=(flux[c]||0)+1;phase[a]=(phase[a]||0)+1;distinct[f.n+':'+sign]??={};
  distinct[f.n+':'+sign][a+':'+m+':'+b]=true;
  examples[a]??={word:f.p,first:a,sum:m,span:b};
  if(f.c.ch.length===4)match++;
 }
 return {flux,phase,patterns:Object.fromEntries(Object.entries(distinct).map(([k,v])=>[k,Object.keys(v).length])),match,examples};
}

console.log(JSON.stringify(audit(),null,2));
