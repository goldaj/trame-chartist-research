/* A joint rather than marginal sign certificate at each closed prefix. */
function state(w){
  let m=0,t=0;const a=[];
  for(let i=0;i<w.length;i++){
    const c=2*i-w.length+1;m+=c*w[i];t+=w[i];if(!w[i])a.push(c);
  }
  return {m,t,a};
}
function cert(w){
  const {m,t,a}=state(w),total=a.reduce((s,v)=>s+v,0);
  let min=0,max=0;
  for(let k=0;k<=a.length;k++){
    const v=t+2*k-a.length;
    const low=m-total+2*min,high=m-total+2*max;
    if(v===0||(v>0?high>=0:low<=0))return false;
    min+=a[k]||0;max+=a[a.length-1-k]||0;
  }
  return true;
}
function brute(w){
  const {m,t,a}=state(w);
  for(let h=0;h<(1<<a.length);h++){
    let u=t,v=m;
    for(let i=0;i<a.length;i++){const k=(h>>i&1)?1:-1;u+=k;v+=a[i]*k;}
    if(u*v>=0)return false;
  }
  return true;
}
function plain(w){
  const {m,t,a}=state(w),r=a.reduce((s,v)=>s+Math.abs(v),0);
  return t*m<0&&Math.abs(t)>a.length&&Math.abs(m)>r;
}
function audit(){
  const c={words:3**8,prefixes:0,joint:0,marginal:0,changed_first:0,joint_only:0};let witness=null;
  for(let k=0;k<c.words;k++){
    const w=Array.from(k.toString(3).padStart(8,"0"),x=>Number(x)-1);
    let jc=0,mc=0;
    for(let i=4;i<=w.length;i++){
      const p=w.slice(0,i);const j=cert(p),m=plain(p);
      if(j!==brute(p)||(m&&!j))throw Error("certificate");
      c.prefixes++;
      if(j&&!jc)jc=i;
      if(m&&!mc)mc=i;
    }
    c.joint+=!!jc;c.marginal+=!!mc;c.changed_first+=jc!==mc;c.joint_only+=!!jc&&!mc;
    if(jc&&!mc&&!witness)witness={w: w.slice(0,jc),cuts:[jc,mc]};
  }
  if(!witness||!cert([0,1,-1,-1,1])||plain([0,1,-1,-1,1]))throw Error("fixture");
  return {counts:c,witness};
}
if(typeof process!=="undefined")console.log(JSON.stringify(audit(),null,2));
