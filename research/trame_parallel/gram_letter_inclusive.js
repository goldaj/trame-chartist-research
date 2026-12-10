const words=n=>Array.from({length:3**n},(_,k)=>{let j=k;return Array.from({length:n},()=>{const t=j%3-1;j=Math.floor(j/3);return t;});});
function sig(w,full){
 let h=[0,0,0],m=0,c=0;w.forEach((v,i)=>{h[v+1]++;m+=(i+1)*v;c+=i>0&&v!==w[i-1];});
 return full? [...h,m,c].join(','):[...h,m].join(',');
}
function groups(n,full){
 const a=new Map();
 for(const w of words(n)){
  const s=sig(w,full),g=a.get(s)||{n:0,mark:0};g.n++;g.mark|=1<<(w[2]+1);a.set(s,g);
 }
 return a;
}
function audit(){
 const t=Array.from({length:5},(_,i)=>[false,true].map(f=>groups(i+4,f)));
 const first=[Array(9).fill(0),Array(9).fill(0)], final=Array.from({length:3},()=>[0,0,0]);let n=0;
 function state(g){return g.n===1?2:((g.mark&(g.mark-1))===0?1:0);}
 for(const w of words(8)){
  let best=[0,0];n++;
  for(let k=4;k<=8;k++){
   const p=w.slice(0,k),a=t[k-4].map((x,i)=>state(x.get(sig(p,i))));
   if(a[1]<a[0])throw Error("refinement downgrades");
   for(let j=0;j<2;j++)if(a[j]&&!best[j])best[j]=k;
   if(k===8)final[a[0]][a[1]]++;
  }
  if(best[0]&&(!best[1]||best[1]>best[0]))throw Error("first");
  for(let j=0;j<2;j++)first[j][best[j]]++;
 }
 return {n,first,final,inclusive_ever:first.map(x=>n-x[0]),
 inclusive_fixed:[final[1].reduce((a,b)=>a+b,0)+final[2].reduce((a,b)=>a+b,0),n-final.reduce((s,v)=>s+v[0],0)]};
}
if(typeof process!=="undefined")console.log(JSON.stringify(audit(),null,2));
