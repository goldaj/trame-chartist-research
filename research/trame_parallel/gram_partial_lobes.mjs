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
const counts={closed:0,exact:0,strict_added:0},rows={},example={};
for(let i=0;i<4**10;i++){
 const w=i.toString(4).padStart(10,'0'),f=scan(w);
 if(!f||f.n<8)continue;
 const left=f.loop,right=f.a-left,small=Math.min(Math.abs(left),Math.abs(right)),big=Math.max(Math.abs(left),Math.abs(right));
 const ok=left*right<0&&2*small>=big;
 counts.closed+=ok;counts.exact+=f.close;counts.strict_added+=ok&&!f.close;
 if(f.close&&!ok)throw Error('lost exact');
 if(ok){
  const r=rows[f.n]??=[0,0];r[0]++;r[1]+=f.close;
  if(!f.close)example.strict??={p:w.slice(0,f.n),...f,right};
 }
}
if(counts.exact!==1664)throw Error('control mismatch');
return {counts,rows,example};
}

console.log(JSON.stringify(audit(),null,2));
