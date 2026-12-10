// For equal unit masses, check global minimum matching via sorted positions.
function area(w){
 let s=0,a=0,u=0,first=0;
 for(let i=0;i<w.length;i++){s+=w[i];a+=s;u+=Math.abs(s);if(u&&!first&&s===0&&a===0)first=i+1;}
 return {s,a,u,first};
}
function audit(){
 let n=0,eligible=0,fixture=null;
 for(let k=4;k<=10;k++){
  const seen=new Map();
  for(let i=0;i<3**k;i++){
   const w=i.toString(3).padStart(k,'0').split('').map(v=>+v-1),r=area(w);n++;
   if(r.s||r.a||r.first!==k)continue;
   eligible++;const p=[],q=[];
   w.forEach((v,j)=>{if(v===1)p.push(j);if(v===-1)q.push(j)});
   const t=p.reduce((s,j,m)=>s+Math.abs(j-q[m]),0);
   if(t!==r.u||p.length!==q.length)throw Error('transport identity');
   const key=[w[0],w.at(-1),p.length].join();
   const a=seen.get(key);if(a&&a.r.u!==r.u&&!fixture)fixture={a,b:{w,r}};
   if(!a)seen.set(key,{w,r});
  }
 }
 if(!fixture)throw Error('alias');
 return {n,eligible,fixture};
}
if(typeof process!=="undefined")console.log(JSON.stringify(audit(),null,2));
