/* Weighted order-count states for a closed series of short blocks. */
function permutations(x){
  if(x.length===0)return [[]];
  const r=[];
  for(let i=0;i<x.length;i++){
    if(x.indexOf(x[i])!==i)continue;
    for(const a of permutations(x.slice(0,i).concat(x.slice(i+1))))r.push([x[i],...a]);
  }
  return r;
}
function step(p,w){
  for(const z of w){p+=z;if(p<=-2)return 1;if(p>=2)return 2;}
  return 0;
}
function scan(w){
  let count=[1,0,0],p=0;
  let c=[0,0,0];
  for(let j=0;j<w.length;j++){
    const s=w[j],paths=permutations(s),n=paths.length;
    const q=[0,count[1]*n,count[2]*n];
    for(const x of paths)q[step(p,x)]+=count[0];
    if(q.reduce((a,x)=>a+x,0)!==count.reduce((a,x)=>a+x,0)*n)throw Error("mass");
    p+=s.reduce((a,x)=>a+x,0);count=q;
    if(!q[1]||!q[2])continue;
    const hit=q[1]+q[2],m=Math.max(q[1],q[2]);
    for(const [i,g] of [4*m>=3*(hit+q[0]),4*m>=3*hit,q[0]===0].entries())if(g&&!c[i])c[i]=j+1;
  }
  return {count,c};
}
function brute(w){
  let p=[[]];
  for(const s of w)p=p.flatMap(a=>permutations(s).map(b=>a.concat(b)));
  const x=[0,0,0];for(const q of p)x[step(0,q)]++;
  return x;
}
function audit(){
  let s=20261210;
  const rand=()=>{s=(Math.imul(s,1664525)+1013904223)>>>0;return ((s>>>8)%3)-1;};
  const c={words:2048,unconditional:0,conditional:0,all_closed:0,changed_conditional:0,changed_all_closed:0,brute:0};let witness=null;
  for(let i=0;i<c.words;i++){
    const w=Array.from({length:3},()=>Array.from({length:4},()=>rand()));
    const a=scan(w),[u,v,b]=a.c;
    if(u&&(!v||v>u))throw Error("nesting");
    if(i<16){if(brute(w).join()!=a.count.join())throw Error("counts");c.brute++;}
    c.unconditional+=!!u;c.conditional+=!!v;c.all_closed+=!!b;
    c.changed_conditional+=u!==v;c.changed_all_closed+=u!==b;
    for(const [k,n] of a.c.entries())if(n&&scan(w.slice(0,n)).c[k]!==n)throw Error("prefix");
    if(u!==v&&!witness)witness={w,a,at_conditional:scan(w.slice(0,v)).count};
  }
  if(!witness)throw Error("no witness");
  return {counts:c,witness};
}
if(typeof process!=="undefined")console.log(JSON.stringify(audit(),null,2));
