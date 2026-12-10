/* Causal closure when a frozen dictionary defeats greedy segmentation. */
function dict(s,sparse=false){
  const words=new Set(["0","1","2"]);
  for(let n=2;n<=3;n++)for(let i=0;i+n<=s.length;i++)if(!sparse||n!==2||i===0)words.add(s.slice(i,i+n));
  return words;
}
function costs(s,d){
  let g=0,i=0;
  while(i<s.length){
    let n=Math.min(3,s.length-i);
    while(!d.has(s.slice(i,i+n)))n--;
    i+=n;g++;
  }
  const b=[0];
  for(let i=1;i<=s.length;i++){
    let best=i;
    for(let n=1;n<=Math.min(i,3);n++)if(d.has(s.slice(i-n,i)))best=Math.min(best,1+b[i-n]);
    b.push(best);
  }
  if(b.at(-1)>g)throw Error("optimum");
  return [g,b.at(-1)];
}
function parse(s,d){
  for(let i=3;i<=s.length;i++){
    const [g,k]=costs(s.slice(0,i),d);
    if(k<g)return i;
  }
  return 0;
}
function audit(){
  const c={words:3**10,native:0,reverse:0,sorted:0,reverse_diff:0,sorted_diff:0,dense_mismatch:0};
  const seen=new Map();let witness=null;
  for(let k=0;k<c.words;k++){
    const s=k.toString(3).padStart(10,"0");
    const a=s.slice(0,5),b=s.slice(5);
    const da=dict(a,true),dr=dict(a.split("").reverse().join(""),true),ds=dict(a.split("").sort().join(""),true);
    c.dense_mismatch+=!!parse(b,dict(a));
    const x=parse(b,da),y=parse(b,dr),z=parse(b,ds);
    c.native+=!!x;c.reverse+=!!y;c.sorted+=!!z;c.reverse_diff+=x!==y;c.sorted_diff+=x!==z;
    if(x&&parse(b.slice(0,x),da)!==x)throw Error("prefix");
    const key=a+":"+b.split("").sort().join("");
    const old=seen.get(key);
    if(old&&old.x!==x)witness??=[old,{s,x,cost:costs(b,da)}];
    seen.set(key,{s,x,cost:costs(b,da)});
  }
  if(!witness||!c.native||c.dense_mismatch)throw Error("no separation");
  return {counts:c,witness};
}
if(typeof process!=="undefined")console.log(JSON.stringify(audit(),null,2));
