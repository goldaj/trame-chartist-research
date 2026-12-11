function weight(x){let n=0;while(x){n++;x&=x-1;}return n;}
function anchors(w,k){
 const all={};for(let i=0;i+k<=w.length;i++){
  const p=w.slice(i,i+k);all[p]=(all[p]||0)|(((1<<k)-1)<<i);
 }
 const req=Object.values(all);let low=w.length,sol=[];
 for(let m=1;m<(1<<w.length);m++){
  const n=weight(m);if(n>low||!req.every(x=>x&m))continue;
  if(n<low){low=n;sol=[];}sol.push(m);
 }
 return {low,sol};
}
function scan(w){
 for(let n=6;n<=w.length;n++){
  const p=w.slice(0,n),a=anchors(p,2),b=anchors(p,3);
  if(a.low!==b.low||a.low<2)continue;
  const shared=a.sol.some(x=>b.sol.includes(x));
  if(!shared)return {n,p,a,b};
 }
 return null;
}
function audit(){
const counts={closed:0,changed_future:0},lengths={},examples={},seen={};
for(let i=0;i<1024;i++){
 const w=i.toString(2).padStart(10,'0'),f=scan(w);
 if(f){
  counts.closed++;counts.changed_future+=JSON.stringify(f)!==JSON.stringify(scan(f.p));
  lengths[f.n]=(lengths[f.n]||0)+1;examples.close??=f;
 }
 for(let n=6;n<=10;n++){
  const p=w.slice(0,n),a=anchors(p,2),b=anchors(p,3);
  if(a.low!==b.low||a.low<2)continue;
  const common=a.sol.some(x=>b.sol.includes(x)),key=[n,[...p].filter(x=>x==='1').length,a.low].join('/');
  let ov=seen[key];
  if(ov&&ov.common!==common)examples.sameCost??=[ov,{p,a,b,common}];
  seen[key]={p,a,b,common};
 }
}
return {counts,lengths,examples};
}

console.log(JSON.stringify(audit(),null,2));
