const DX=[1,0,-1,0],DY=[0,1,0,-1];
function scan(w){
 let x=0,y=0,a=0,loop=0,age=0;const p=new Map();
 for(let i=0;i<w.length;i++){
  const t=Number(w[i]);a+=x*DY[t]-y*DX[t];x+=DX[t];y+=DY[t];
  if(x===0&&y===0)return {n:i+1,a,loop,age,close:i>=7&&a===0&&loop!==0};
  const key=(x+16)*32+y+16,prev=p.get(key);
  if(prev&&a!==prev.a&&!loop){loop=a-prev.a;age=i-prev.i;}
  if(!prev)p.set(key,{a,i});
 }
 return null;
}
function audit(){
const scenarios={uniform:[5,5,5,5],axis_imbalance:[7,3,7,3],direction_imbalance:[6,5,4,5]},weighted=Object.fromEntries(Object.keys(scenarios).map(k=>[k,0]));let n=0;
for(let i=0;i<4**10;i++){
 const w=i.toString(4).padStart(10,'0'),f=scan(w);
 if(!f?.close)continue;n++;
 for(const [k,p] of Object.entries(scenarios)){let q=1;for(const x of w)q*=p[Number(x)];weighted[k]+=q;}
}
if(n!==1664)throw Error('wrong closure');
return {n,scenarios:Object.fromEntries(Object.entries(weighted).map(([k,s])=>[k,{weighted:s,prob:s/20**10,train_hours:35044*s/20**10,train_days:1441*s/20**10}]))};
}

console.log(JSON.stringify(audit(),null,2));
