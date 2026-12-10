const cost=a=>{const f=[0,0,0];for(const j of a)f[j]++;return a.length-Math.max(...f);};
function scores(w){
 const out=[Infinity,Infinity],l=[0,0,0],r=[0,0,0];for(const x of w)r[x]++;
 for(let i=1;i<=w.length-2;i++){
  const j=w[i-1];l[j]++;r[j]--;
  if(i>=2)out[i%2]=Math.min(out[i%2],w.length-Math.max(...l)-Math.max(...r));
 }
 return out;
}
function cuts(w,validate=false){
 let p=0,prev=0,y=0,z=0;
 for(let k=5;k<=w.length;k++){
  const a=w.slice(0,k),b=scores(a),s=Math.sign(b[1]-b[0]);
  if(validate){
   const q=[Infinity,Infinity];
   for(let j=2;j<=k-2;j++)q[j%2]=Math.min(q[j%2],cost(a.slice(0,j))+cost(a.slice(j)));
   if(q.some((x,i)=>x!==b[i]))throw Error("literal");
  }
  if(k>5&&!z&&s!==prev)z=k;
  if(s){if(p&&s!==p&&!y)y=k;p=s;}prev=s;
 }
 return [y,z];
}
function audit(){
 const ans={n:0,strict:0,non_strict:0,delayed:0,mixed:0},gs=new Map();let witness;
 for(let n=0;n<3**9;n++){
  let t=n;const w=Array.from({length:9},()=>{const j=t%3;t=Math.floor(t/3);return j;});
  const c=cuts(w,true);ans.n++;ans.strict+=c[0]>0;ans.non_strict+=c[1]>0;ans.delayed+=c[0]>c[1];
  if(c.some((x,i)=>x!==cuts(w.map(j=>(j+1)%3))[i]))throw Error("relabel");
  for(let k=5;k<=9;k++)if(cuts(w.slice(0,k)).some((x,i)=>x!==(c[i]<=k?c[i]:0)))throw Error("prefix");
  const key=w.slice().sort().join(''),g=gs.get(key)||new Map();
  if(!g.has(c[0]))g.set(c[0],w);
  if(!witness&&g.size>1)witness=[...g.values()].map(w=>({w,c:cuts(w)}));
  gs.set(key,g);
 }
 ans.mixed=[...gs.values()].filter(g=>g.size>1).length;
 return {...ans,witness};
}
if(typeof process!=="undefined")console.log(JSON.stringify(audit(),null,2));
