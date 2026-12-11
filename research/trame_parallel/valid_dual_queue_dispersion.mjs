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
const counts={eligible:0,passes:0},rows={},seen={},examples={};
for(let i=0;i<4096;i++){
 const w=i.toString(2).padStart(12,'0'),f=scan(w);
 if(!f||f.n<6)continue;
 const take=3*f.s>=f.n*f.n;
 counts.eligible++;counts.passes+=+take;
 const row=rows[f.n]??={n:0,passes:0,min:Infinity,max:0};row.n++;row.passes+=+take;row.min=Math.min(row.min,f.s);row.max=Math.max(row.max,f.s);
 const key=JSON.stringify([f.n,f.depth]);const old=seen[key];
 if(old&&old.take!==take)examples.matched??=[old,{prefix:w.slice(0,f.n),...f,take}];
 seen[key]={prefix:w.slice(0,f.n),...f,take};
}
if(counts.eligible!==306)throw Error('control mismatch');
return {counts,rows,examples};
}

console.log(JSON.stringify(audit(),null,2));
