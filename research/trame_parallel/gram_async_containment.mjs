function step(set,ch,drop) {
 return [...new Set(set.map(x=>ch==='0'?(x+1)%3:(x===drop?0:x)))].sort();
}
function scanOriginal(word){
 let a=[0,1,2],b=a.slice(),u=0,v=0;
 for(let i=0;i<word.length;i++){
  a=step(a,word[i],2);b=step(b,word[i],1);
  if(!u&&a.length===1)u=i+1;if(!v&&b.length===1)v=i+1;
  if(u&&v)return {n:i+1,u,v,a:a[0],b:b[0],accept:Math.abs(u-v)>=2&&a[0]!==b[0]};
 }
 return null;
}
function trace(word){
 let a=[0,1,2],b=a.slice(),u=0,v=0,s=[];
 for(let i=0;i<word.length;i++){
  a=step(a,word[i],2);b=step(b,word[i],1);
  if(!u&&a.length===1)u=i+1;if(!v&&b.length===1)v=i+1;
  if(u&&v)return {n:i+1,u,v,a:a[0],b:b[0],s};
  if(u||v)s.push(+(u?b.includes(a[0]):a.includes(b[0])));
 }
 return null;
}
function audit(){
const counts={closed:0,ever:0,changes:0,reentry:0,alias:0},samples={},seen={};
for(let i=0;i<4096;i++){
 const w=i.toString(2).padStart(12,'0'),f=trace(w),r=scanOriginal(w);
 if(!f||Math.abs(f.u-f.v)<3)continue;
 if(!r||f.n!==r.n)throw Error('wrong closure');
 counts.closed++;counts.ever+=+(f.s.includes(1));counts.changes+=+(new Set(f.s).size>1);
 const reentry=f.s.join('').includes('01');counts.reentry+=+reentry;
 let key=JSON.stringify([f.n,f.u,f.v,f.a,f.b,[...w.slice(0,f.n)].filter(x=>x==='1').length]);
 const old=seen[key];
 if(old&&old.s.join('')!==f.s.join(''))samples.matched??=[old,{w:w.slice(0,f.n),...f}];
 seen[key]={w:w.slice(0,f.n),...f};
}
if(counts.closed!==1186)throw Error('support');
return {counts,samples};
}

console.log(JSON.stringify(audit(),null,2));
