function cut(w){
 const sum=[0,0,0,0],time=[0,0,0,0],dir=[0,0,0,0];
 let together=0,latch=0;
 for(let i=0;i<w.length;i++){
   for(let j=0;j<=Math.min(i,3);j++){
     if(time[j])continue;
     sum[j]+=w[i];
     if(Math.abs(sum[j])>=3){time[j]=i+1;dir[j]=Math.sign(sum[j]);}
   }
   for(const s of [-1,1]){
     if(!together&&dir.filter((x,j)=>x===s&&time[j]===i+1).length>=2)together=i+1;
     if(!latch&&dir.filter(x=>x===s).length>=2)latch=i+1;
   }
 }
 return [together,latch,time[0]];
}
function audit(){
 const alphabet=[-2,-1,1,2], gs=new Map(),out={n:0,together:0,latched:0,first:0,diff:0,mixed:0,delayed:0,suppressed:0};
 let fixture,delay;
 for(let n=0;n<16384;n++){
  const w=Array.from({length:7},(_,i)=>alphabet[(n>>(2*i))&3]),z=cut(w);
  if(z.some((a,i)=>a!==cut(w.map(j=>-j))[i]))throw Error("reflection");
  for(let k=1;k<=7;k++)if(cut(w.slice(0,k)).some((a,i)=>a!==(z[i]<=k?z[i]:0)))throw Error("prefix");
  out.n++;out.together+=z[0]>0;out.latched+=z[1]>0;out.first+=z[2]>0;out.diff+=z[0]!==z[1];
  out.delayed+=z[0]>z[1];out.suppressed+=z[0]===0&&z[1]>0;
  if(!delay&&z[0]>z[1])delay={word:w,cut:z};
  if(z[0]&&(!z[1]||z[1]>z[0]))throw Error("control");
  const key=w.slice().sort((a,b)=>a-b).join(','),g=gs.get(key)||new Map();
  if(!g.has(z[0]))g.set(z[0],w);
  if(!fixture&&g.size>1)fixture=[...g.values()].map(word=>({word,cut:cut(word)}));
  gs.set(key,g);
 }
 out.mixed=[...gs.values()].filter(g=>g.size>1).length;
 return {...out,fixture,delay};
}
if(typeof process!=="undefined")console.log(JSON.stringify(audit(),null,2));
