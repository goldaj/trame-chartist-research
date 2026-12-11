function compare(w){
 const v=[];for(let i=0;i<w.length;i++)if(w[i]==='1')v.push(i);
 const n=v.length;if(n<2||n>w.length-2)return null;
 const tab=[];for(let j=0;j<=w.length-n;j++){
  const outside=v.filter(i=>i<j||i>=j+n).length;
  const travel=v.reduce((acc,i,l)=>acc+Math.abs(i-(j+l)),0);
  tab.push({j,outside,travel});
 }
 const h=Math.min(...tab.map(x=>x.outside)),q=Math.min(...tab.map(x=>x.travel));
 const a=tab.filter(x=>x.outside===h),b=tab.filter(x=>x.travel===q);
 return {m:n,h,q,a,b,disagree:h>0&&!a.some(x=>x.travel===q)};
}
function scan(w){
 for(let n=6;n<=w.length;n++){
  const p=w.slice(0,n),v=compare(p);
  if(v?.disagree)return {n,p,...v};
 }return null;
}
function audit(){
const counts={closed:0,changed_future:0},rows={},seen={},examples={};
for(let i=0;i<4096;i++){
 const w=i.toString(2).padStart(12,'0'),f=scan(w);
 if(f){counts.closed++;counts.changed_future+=JSON.stringify(f)!==JSON.stringify(scan(f.p));rows[f.n]=(rows[f.n]||0)+1;examples.close??=f;}
 for(let n=6;n<=w.length;n++){
  const p=w.slice(0,n),r=compare(p);if(!r)continue;
  const k=[n,r.m,r.h,r.q].join('/'),old=seen[k];
  if(old&&old.disagree!==r.disagree)examples.sameOptima??=[old,{p,...r}];
  seen[k]={p,...r};
 }
}
return {counts,rows,examples};
}

console.log(JSON.stringify(audit(),null,2));
