/* Causal first passage across unknown orders within closed groups. */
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
  for(const z of w){p+=z;if(p<=-2)return -1;if(p>=2)return 1;}
  return 0;
}
function scan(w){
  let bits=1,p=0,amb=0,cut=0,actual=0;
  for(let i=0;i<w.length;i++){
    const s=w[i];
    if(!actual&&step(p,s))actual=i+1;
    let b=bits&6;
    if(bits&1)for(const y of permutations(s)){
      const k=step(p,y);b|=k===0?1:k<0?2:4;
    }
    bits=b;p+=s.reduce((a,x)=>a+x,0);
    if((bits&6)===6&&!amb)amb=i+1;
    if(bits===6&&!cut)cut=i+1;
  }
  return {bits,cut,amb,actual};
}
function brute(w){
  let ps=[[]];
  for(const p of w)ps=ps.flatMap(x=>permutations(p).map(y=>x.concat(y)));
  return ps.reduce((b,x)=>{const a=step(0,x);return b|(a===0?1:a<0?2:4);},0);
}
function audit(){
  let s=20261210;
  const rand=()=>{s=(Math.imul(s,1664525)+1013904223)>>>0;return ((s>>>8)%3)-1;};
  const c={words:2048,closed:0,ambiguous:0,actual:0,changed_vs_amb:0,brute:0};let witness=null;
  for(let i=0;i<c.words;i++){
    const w=Array.from({length:3},()=>Array.from({length:4},()=>rand()));
    const a=scan(w);
    if(i<16){if(brute(w)!==a.bits)throw Error("brute");c.brute++;}
    c.closed+=!!a.cut;c.ambiguous+=!!a.amb;c.actual+=!!a.actual;c.changed_vs_amb+=a.cut!==a.amb;
    if(a.cut&&scan(w.slice(0,a.cut)).cut!==a.cut)throw Error("prefix");
    if(a.cut&&a.cut!==a.amb&&!witness)witness={w,a};
  }
  if(!witness)throw Error("no witness");
  return {counts:c,witness};
}
if(typeof process!=="undefined")console.log(JSON.stringify(audit(),null,2));
