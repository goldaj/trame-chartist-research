function scan(w){
 const fifo=[],lifo=[],af=[],al=[];let depth=0;
 for(let i=0;i<w.length;i++){
  if(w[i]==='1'){fifo.push(i);lifo.push(i);depth=Math.max(depth,fifo.length);}
  else{
   if(!fifo.length)return null;
   af.push(i-fifo.shift());al.push(i-lifo.pop());
   if(!fifo.length){
    const f=Math.max(...af),l=Math.max(...al),s=al.reduce((a,x)=>a+x*x,0)-af.reduce((a,x)=>a+x*x,0);
    if(af.reduce((a,x)=>a+x,0)!==al.reduce((a,x)=>a+x,0))throw Error('different total ages');
    return {n:i+1,depth,f,l,s,closed:l-f>=2};
   }
  }
 }
 return null;
}
function audit(){
const counts={returns:0,closed:0,changed_future:0},lengths={},seen={},examples={};
for(let i=0;i<4096;i++){
 const w=i.toString(2).padStart(12,'0'),f=scan(w);
 if(!f)continue;
 const prefix=w.slice(0,f.n);counts.changed_future+=JSON.stringify(f)!==JSON.stringify(scan(prefix));
 counts.returns++;counts.closed+=+f.closed;
 const a=lengths[f.n]??=[0,0];a[0]++;a[1]+=+f.closed;
 const key=JSON.stringify([f.n,f.depth]);const old=seen[key];
 if(old&&old.closed!==f.closed)examples.matched??=[old,{prefix,...f}];
 seen[key]={prefix,...f};
}
return {counts,lengths,examples};
}

console.log(JSON.stringify(audit(),null,2));
