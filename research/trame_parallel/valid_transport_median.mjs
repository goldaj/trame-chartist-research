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
const counts={checked:0,mismatch:0,closed:0},rows={},seen={},examples={};
for(let n=6;n<=12;n++)for(let i=0;i<2**n;i++){
 const w=i.toString(2).padStart(n,'0'),f=compare(w);if(!f)continue;
 const v=[];for(let j=0;j<w.length;j++)if(w[j]==='1')v.push(j-v.length);
 const lo=v[Math.floor((v.length-1)/2)],hi=v[Math.floor(v.length/2)];
 const expect=Array.from({length:hi-lo+1},(_,j)=>lo+j);
 counts.checked++;counts.mismatch+=JSON.stringify(expect)!==JSON.stringify(f.b.map(x=>x.j));
 if(n!==12)continue;
 const s=scan(w);if(!s)continue;counts.closed++;
 const gap=Math.min(...s.a.map(x=>Math.min(...s.b.map(y=>Math.abs(x.j-y.j)))));
 rows[gap]=(rows[gap]||0)+1;
 const key=[s.n,s.m,s.h,s.q].join('/'),old=seen[key];
 if(old&&old.gap!==gap)examples.sameOptima??=[old,{p:s.p,gap,key}];
 seen[key]={p:s.p,gap,key};
}
if(counts.closed!==2424)throw Error('wrong closure');
return {counts,rows,examples};
}

console.log(JSON.stringify(audit(),null,2));
