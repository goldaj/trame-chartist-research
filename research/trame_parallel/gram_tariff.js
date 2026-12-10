/* Weighted dynamic parsing on a lexicon frozen from a preceding fragment. */
function dict(s,mode){
  const n=new Map();
  for(let k=2;k<=3;k++)for(let i=0;i+k<=s.length;i++){
    const p=s.slice(i,i+k);n.set(p,(n.get(p)||0)+1);
  }
  return new Map([["0",mode===2?1:9],["1",mode===2?1:9],["2",mode===2?1:9],
     ...Array.from(n,([w,c])=>[w,mode===2?1:9+3*w.length-(mode===0?3*Math.floor(Math.log2(c)):0)])]);
}
function evalword(s,d){
  const b=[0];let g=0,i=0;
  while(i<s.length){
    let m=1,price=d.get(s[i]);
    for(let n=2;n<=Math.min(3,s.length-i);n++){
      const p=d.get(s.slice(i,i+n));
      if(p!==undefined&&p*m<=price*n){m=n;price=p;}
    }
    i+=m;g+=price;
  }
  for(let i=1;i<=s.length;i++){
    b[i]=b[i-1]+d.get(s[i-1]);
    for(let n=2;n<=Math.min(3,i);n++){const p=d.get(s.slice(i-n,i));if(p!==undefined)b[i]=Math.min(b[i],b[i-n]+p);}
  }
  if(b.at(-1)>g)throw Error("optimum");
  return [g,b.at(-1)];
}
function parse(s,d){
  for(let i=3;i<=s.length;i++){
    const z=evalword(s.slice(0,i),d);
    if(z[1]<z[0])return i;
  }
  return 0;
}
function audit(){
  const c={words:3**10,weighted:0,fixed:0,unit:0,reverse:0,weighted_vs_fixed:0,weighted_vs_reverse:0};
  let witness=null;
  for(let k=0;k<c.words;k++){
    const s=k.toString(3).padStart(10,"0");
    const a=s.slice(0,5),b=s.slice(5);
    const d=dict(a,0);
    const w=parse(b,d),f=parse(b,dict(a,1)),u=parse(b,dict(a,2)),r=parse(b,dict(a.split("").reverse().join(""),0));
    c.weighted+=!!w;c.fixed+=!!f;c.unit+=!!u;c.reverse+=!!r;
    c.weighted_vs_fixed+=w!==f;c.weighted_vs_reverse+=w!==r;
    if(w&&!f&&!witness)witness={s,w,f,u,r,costs:evalword(b.slice(0,w),d)};
    if(w&&parse(b.slice(0,w),d)!==w)throw Error("prefix");
  }
  if(c.unit||!witness)throw Error("missing controls");
  return {counts:c,witness};
}
if(typeof process!=="undefined")console.log(JSON.stringify(audit(),null,2));
