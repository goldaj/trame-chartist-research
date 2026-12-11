const A=[-2,-1,1,2],cache=new Map();
function next(p,a,s,d){
 const q=p+d,r=a+Number(s!==0&&s!==Math.sign(d)),z=Math.sign(d);
 const x=Math.abs(q)>=4,y=r>=3;
 return [q,r,z,x?(y?3:1):(y?2:0)];
}
function all(p,a,s,t){
 const key=[p,a,s,t].join(",");if(cache.has(key))return cache.get(key);
 const z=[0,0,0,0];
 if(!t)z[0]=1;else for(let d of A){
  const [q,r,k,y]=next(p,a,s,d);
  if(y)z[y]+=4**(t-1);
  else all(q,r,k,t-1).forEach((w,i)=>z[i]+=w);
 }
 cache.set(key,z);return z;
}
function cuts(w){
 let p=0,a=0,s=0,main=0,strict=0,maj=0,near=0,actual=0,typ=0,exact=0,main_len=0;
 for(let i=0;i<w.length;i++){
  const [q,r,k,y]=next(p,a,s,w[i]);p=q;a=r;s=k;
  if(y){actual=i+1;exact=y;break;}
  if(i<1)continue;
  const [n,h,b,tie]=all(p,a,s,3);
  const win=(h>0&&b===0&&tie===0)?1:(b>0&&h===0&&tie===0)?2:0;
  if(!main&&win){main=i+1;typ=win;main_len=h+b;}
  if(!strict&&(h===64||b===64))strict=i+1;
  if(!maj&&(h>32||b>32))maj=i+1;
  if(!near&&(Math.abs(p)===3||a===2))near=i+1;
 }
 return [main,strict,maj,near,actual,typ,exact,main_len];
}
function sweep(){
 const counts={words:4**8,main:0,strict:0,plurality:0,near:0,actual:0,fresh_label:0,modal_diff:0,near_diff:0,no_close_within3:0};
 const hist={},kind={},examples={};
 for(let a=0;a<4**8;a++){
  const w=Array.from({length:8},(_,i)=>A[(a>>(2*i))&3]);const [m,s,v,n,e,t,x,mass]=cuts(w);
  if(m){
   counts.main++;hist[m]=(hist[m]??0)+1;kind[t]=(kind[t]??0)+1;
   if(e&&e<=m+3){if(t!==x)throw Error("invalid certificate");counts.fresh_label++;}
   if(m+3<=8&&(!e||e>m+3))counts.no_close_within3++;
   if(m!==n)examples.near??=w;
  }
  if(s)counts.strict++;if(v)counts.plurality++;if(n)counts.near++;if(e)counts.actual++;
  if(m!==v)counts.modal_diff++;if(m!==n)counts.near_diff++;
 }
 return {counts,hist,kind,states:cache.size,examples};
}
console.log(JSON.stringify(sweep(),null,2));