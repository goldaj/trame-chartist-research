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
const counts={returns:0,zero:0,closed:0,changed_future:0},rows={},seen={},examples={};
for(let i=0;i<4**10;i++){
 const w=i.toString(4).padStart(10,'0'),f=scan(w);
 if(!f)continue;counts.returns++;
 if(f.a!==0||f.n<8)continue;counts.zero++;
 const prefix=w.slice(0,f.n),key=[...prefix].sort().join('');
 counts.closed+=+f.close;const r=rows[f.n]??=[0,0];r[0]++;r[1]+=+f.close;
 if(f.close)counts.changed_future+=JSON.stringify(f)!==JSON.stringify(scan(prefix));
 const old=seen[key];
 if(old&&old.close!==f.close)examples.sameBag??=[old,{prefix,...f}];
 seen[key]={prefix,...f};
}
return {counts,rows,examples};
}

console.log(JSON.stringify(audit(),null,2));
