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
function side(r){
 const min=r.b[0].j,max=r.b.at(-1).j;
 return r.a.every(x=>x.j<min)?-1:r.a.every(x=>x.j>max)?1:0;
}
function audit(){
const counts={closed:0,reverseMismatch:0},rows={},seen={},examples={};
for(let i=0;i<4096;i++){
 const w=i.toString(2).padStart(12,'0'),f=scan(w);
 if(!f)continue;counts.closed++;
 const s=side(f),r=compare([...f.p].reverse().join(''));
 counts.reverseMismatch+=side(r)!==-s;
 rows[s]=(rows[s]||0)+1;
 const gap=Math.min(...f.a.flatMap(x=>f.b.map(y=>Math.abs(x.j-y.j))));
 const key=[f.n,f.m,f.h,f.q,gap].join('/'),old=seen[key];
 if(old&&old.s!==s)examples.sameOptima??=[old,{p:f.p,s,key}];
 seen[key]={p:f.p,s,key};
}
if(counts.closed!==2424)throw Error('wrong closure');
return {counts,rows,examples};
}

console.log(JSON.stringify(audit(),null,2));
