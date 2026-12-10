/* Compare first boundary, not the extrema alone, in a cross-asset word. */
function paths([o,h,l,c]){return [[o,h,l,c],[o,l,h,c]];}
function first(a,b,r,s){
  for(let i=0;i<4;i++){
    const u=a[i]*s,v=b[i]*r;
    if(4*u>5*v)return 1;
    if(5*u<4*v)return -1;
  }
  return 0;
}
function scan(w){
  const [r,s]=[w[0][0][0],w[0][1][0]];
  let last=false,firstClose=0,amb=0,fixed=0;
  for(let i=0;i<w.length;i++){
    const [a,b]=w[i],x=paths(a),y=paths(b),raw=first(x[0],y[0],r,s);
    const set=new Set(x.flatMap(p=>y.map(q=>first(p,q,r,s))));
    if(last&&set.has(1)&&set.has(-1)&&!firstClose){firstClose=i+1;fixed=raw;}
    amb+=set.has(1)&&set.has(-1);
    last=set.size===1&&!set.has(0);
  }
  return {firstClose,amb,fixed};
}
function audit(){
  let s=20261210;
  const rand=(n)=>{s=(Math.imul(s,1664525)+1013904223)>>>0;return (s>>>8)%n;};
  const c={words:4096,closures:0,ambiguous_candles:0,chosen_order_neutral_at_close:0};let witness=null;
  for(let i=0;i<c.words;i++){
    let p=10,q=10;const w=[];
    for(let n=0;n<6;n++){
      const a=8+rand(5),b=8+rand(5);
      w.push([[p,Math.max(p,a)+rand(4),Math.min(p,a)-rand(4),a],
              [q,Math.max(q,b)+rand(4),Math.min(q,b)-rand(4),b]]);
      p=a;q=b;
    }
    const a=scan(w);
    c.closures+=!!a.firstClose;c.ambiguous_candles+=a.amb;c.chosen_order_neutral_at_close+=!!a.firstClose&&a.fixed===0;
    if(a.firstClose){
      if(scan(w.slice(0,a.firstClose)).firstClose!==a.firstClose)throw Error("prefix");
      if(a.fixed===0&&!witness)witness={w:w.slice(0,a.firstClose),a};
    }
  }
  if(!witness)throw Error("no witness");
  return {counts:c,witness};
}
if(typeof process!=="undefined")console.log(JSON.stringify(audit(),null,2));
