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
 let n=12,first={},examples={},net={},mirror=0;
 for(let i=0;i<2**n;i++){
  const w=i.toString(2).padStart(n,'0'),f=scan(w),r=scan(w.replaceAll('0','x').replaceAll('1','0').replaceAll('x','1'));if((f?.n||0)!==(r?.n||0))mirror++;
  if(!f)continue;
  first[f.n]=(first[f.n]||0)+1;net[f.c.asym]=(net[f.c.asym]||0)+1;examples[f.n]??=f;
 }
 return {first,examples,net,mirror};
}

console.log(JSON.stringify(audit(),null,2));
