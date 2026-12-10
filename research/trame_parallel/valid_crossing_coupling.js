/* Joint count geometry for two thresholds and optional shared excursions. */
function marks(w){
  return [.5,-.5].map(k=>w.slice(1).reduce((s,v,i)=>s+((v>k)!==(w[i]>k)),0));
}
function choices([o,h,l,c]){
  return [marks([o,h,l,c]),marks([o,l,h,c])];
}
function inspect(w){
  let states=new Set(["0,0"]),baseU=0,baseL=0,A=0,B=0,C=0,first=0,sum=0;
  let fixture=null;
  for(let i=0;i<w.length;i++){
    const [x,y]=choices(w[i]);
    const lo=x.map((v,j)=>Math.min(v,y[j])), hi=x.map((v,j)=>Math.max(v,y[j]));
    if(x.some((v,j)=>v!==lo[j])&&y.some((v,j)=>v!==lo[j]))throw Error("negative coupling");
    const a=hi[0]-lo[0],b=hi[1]-lo[1];
    if(![0,2].includes(a)||![0,2].includes(b))throw Error("unexpected move");
    baseU+=lo[0];baseL+=lo[1];
    A+=a>0&&b===0; B+=b>0&&a===0; C+=a>0&&b>0;
    states=new Set([...states].flatMap(k=>{const [u,v]=k.split(",").map(Number);return [x,y].map(([a,b])=>[u+a,v+b].join(","));}));
    let holes=0;
    for(let u=0;u<=A+C;u++)for(let v=0;v<=B+C;v++){
      const ok=Math.max(0,u-A,v-B)<=Math.min(C,u,v);
      const U=baseU+2*u,L=baseL+2*v;
      if(ok!==states.has([U,L].join(",")))throw Error("formula");
      if(!ok){holes++;fixture??={u:U,l:L,baseU,baseL,A,B,C};}
    }
    if(holes&&!first)first=i+1;
    sum+=holes;
  }
  return {first,sum,fixture};
}
function audit(){
  let s=20261210;
  const rand=(n)=>{s=(Math.imul(s,1664525)+1013904223)>>>0;return (s>>>8)%n;};
  const c={words:4096,prefixes:0,joint_vs_independent:0,total_absent_pairs:0};let witness=null;
  for(let i=0;i<c.words;i++){
    let o=0;const w=[];
    for(let n=0;n<8;n++){
      const cl=rand(5)-2;w.push([o,Math.max(o,cl)+rand(3),Math.min(o,cl)-rand(3),cl]);o=cl;
    }
    const a=inspect(w);c.prefixes+=w.length;c.joint_vs_independent+=!!a.first;c.total_absent_pairs+=a.sum;
    if(a.first&&!witness)witness={w:w.slice(0,a.first),...a.fixture};
    if(a.first&&inspect(w.slice(0,a.first)).first!==a.first)throw Error("prefix");
  }
  if(!witness)throw Error("no witness");
  return {counts:c,witness};
}
if(typeof process!=="undefined")console.log(JSON.stringify(audit(),null,2));
