/* Earliest simple rational separating two cumulative pulse rates. */
function sep(a,b,n,cap){
  const u=Math.min(a,b),v=Math.max(a,b);
  for(let d=2;d<=cap;d++){
    const r=Math.floor(u*d/n)+1, hi=Math.ceil(v*d/n)-1;
    if(r<=hi)return {d,unique:r===hi,r};
  }
  return {d:Infinity,unique:false,r:-1};
}
function scan(x,y){
  let a=0,b=0,old={d:Infinity},half0=false,gap0=false;
  const cut=[0,0,0];
  for(let n=1;n<=x.length;n++){
    a+=x[n-1];b+=y[n-1];
    const s=sep(a,b,n,5),half=2*Math.min(a,b)<n&&2*Math.max(a,b)>n,gap=3*Math.abs(a-b)>=n;
    if(n>=4){
      if(old.d>5&&s.d<=5&&s.unique&&!cut[0])cut[0]=n;
      if(!half0&&half&&!cut[1])cut[1]=n;
      if(!gap0&&gap&&!cut[2])cut[2]=n;
    }
    old=s;half0=half;gap0=gap;
  }
  return cut;
}
function audit(){
  const c={words:65536,main:0,half:0,gap:0,diff_half:0,diff_gap:0};
  const words=Array.from({length:256},(_,i)=>Array.from(i.toString(2).padStart(8,"0"),Number));
  const seen=new Map();let witness=null;
  for(const x of words)for(const y of words){
    const [a,b,d]=scan(x,y);
    c.main+=!!a;c.half+=!!b;c.gap+=!!d;c.diff_half+=a!==b;c.diff_gap+=a!==d;
    if(a&&scan(x.slice(0,a),y.slice(0,a))[0]!==a)throw Error("prefix");
    const k=x.reduce((s,v)=>s+v,0)+":"+y.reduce((s,v)=>s+v,0);
    const old=seen.get(k);
    if(old&&old.a!==a&&!witness)witness=[old,{x,y,a}];
    seen.set(k,{x,y,a});
  }
  if(!witness||!c.main)throw Error("no witness");
  return {counts:c,witness};
}
if(typeof process!=="undefined")console.log(JSON.stringify(audit(),null,2));
