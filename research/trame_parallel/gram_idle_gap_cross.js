// Two pulse clocks, known idle slots have elapsed-time meaning.
function close(w){
 const last=[-1,-1],gap=[0,0];let rank=0;
 for(let j=0;j<w.length;j++){
  const z=w[j];
  if(z===0)continue;
  const i=z-1;
  if(last[i]>=0)gap[i]=j-last[i];last[i]=j;
  if(!gap[0]||!gap[1])continue;
  const v=Math.sign(gap[0]-gap[1]);
  if(v&&rank&&v!==rank)return j+1;
  if(v)rank=v;
 }
 return 0;
}
function audit(){
 let n=0,closures=0,versus_event=0,fixture=null,by={};
 for(let k=5;k<=10;k++){
  const seen=new Map();let count=0;
  for(let j=0;j<3**k;j++){
   const w=j.toString(3).padStart(k,'0').split('').map(Number),a=close(w),v=w.filter(Boolean),on=w.flatMap((x,i)=>x?[i]:[]),b=close(v);
   n++;closures+=!!a;count+=!!a;
   if(a!==(b?on[b-1]+1:0))versus_event++;
   if(k<=6)for(let l=0;l<=k;l++)if(close(w.slice(0,l))!==(a<=l?a:0))throw Error('repaint');
   if(close(w.map(z=>z?3-z:0))!==a)throw Error('sign asymmetry');
   const gaps=on.slice(1).map((x,i)=>x-on[i]).sort((a,b)=>a-b);
   const id=JSON.stringify([v,on[0],on.at(-1),gaps]),old=seen.get(id);
   if(old&&old.a!==a&&!fixture)fixture={a:old,b:{w,a},gaps,events:v};
   if(!old)seen.set(id,{w,a});
  }
  by[k]=count;
 }
 if(!fixture||!versus_event||!closures)throw Error('alias');
 return {n,closures,versus_event,by,fixture};
}
if(typeof process!=="undefined")console.log(JSON.stringify(audit(),null,2));
