function step(set,ch,drop) {
 return [...new Set(set.map(x=>ch==='0'?(x+1)%3:(x===drop?0:x)))].sort();
}
function scan(word){
 let a=[0,1,2],b=a.slice(),u=0,v=0;
 for(let i=0;i<word.length;i++){
  a=step(a,word[i],2);b=step(b,word[i],1);
  if(!u&&a.length===1)u=i+1;if(!v&&b.length===1)v=i+1;
  if(u&&v)return {n:i+1,u,v,a:a[0],b:b[0],accept:Math.abs(u-v)>=2&&a[0]!==b[0]};
 }
 return null;
}
function audit(){
const counts={paired:0,closed:0,simultaneous:0,sameTerminal:0,diffBeforeBoth:0},byLength={},seen={},examples={};
for(let i=0;i<4096;i++){
 const w=i.toString(2).padStart(12,'0'),f=scan(w);
 if(!f)continue;
 counts.paired++;counts.closed+=+f.accept;counts.simultaneous+=+(f.u===f.v);counts.sameTerminal+=+(f.a===f.b);
 const prefix=w.slice(0,f.n);if(JSON.stringify(f)!==JSON.stringify(scan(prefix)))counts.diffBeforeBoth++;
 if(f.accept)byLength[f.n]=(byLength[f.n]||0)+1;
 const key=JSON.stringify([f.n,[...prefix].filter(x=>x==='1').length]);
 let old=seen[key]; if(old&&old.accept!==f.accept)examples.matched??=[old,{prefix,...f}];
 seen[key]={prefix,...f};
}
return {counts,byLength,examples};
}

console.log(JSON.stringify(audit(),null,2));
