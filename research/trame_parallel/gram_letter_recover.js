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
 const tables=Array.from({length:5},(_,i)=>[false,true].map(f=>groups(i+4,f)));
 const c={n:0,recovered:0,less:0,whole:0,diff:0,mixed:0};let witness;const gs=new Map();
 function cuts(w){
  const z=[0,0,0];
  for(let n=4;n<=w.length;n++){
   const p=w.slice(0,n),[a,b]=tables[n-4].map((x,i)=>x.get(sig(p,i)));
   const only=j=>j.n>1&&(j.mark&(j.mark-1))===0;
   [only(b),only(a),b.n===1].forEach((q,i)=>{if(q&&!z[i])z[i]=n;});
  }
  return z;
 }
 for(const w of words(8)){
  const z=cuts(w);
  if(z.some((a,i)=>a!==cuts(w.map(x=>-x))[i]))throw Error("mirror");
  for(let n=4;n<=8;n++)if(cuts(w.slice(0,n)).some((a,i)=>a!==(z[i]<=n?z[i]:0)))throw Error("prefix");
  c.n++;c.recovered+=z[0]>0;c.less+=z[1]>0;c.whole+=z[2]>0;c.diff+=z[0]!==z[1];
  const k=w.slice().sort((x,y)=>x-y).join(','),g=gs.get(k)||new Map();
  if(!g.has(z[0]))g.set(z[0],w);
  if(!witness&&g.size>1)witness=[...g.values()].map(w=>({w,c:cuts(w)}));gs.set(k,g);
 }
 c.mixed=[...gs.values()].filter(g=>g.size>1).length;
 return {...c,witness};
}
if(typeof process!=="undefined")console.log(JSON.stringify(audit(),null,2));
