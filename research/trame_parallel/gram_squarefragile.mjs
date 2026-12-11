function smallestSquare(word) {
 for(let k=1;2*k<=word.length;k++) for(let i=0;i+2*k<=word.length;i++)
   if(word.slice(i,i+k)===word.slice(i+k,i+2*k))return k;
 return 0;
}
function scan(word){
 for(let n=6;n<=word.length;n++){
  const w=word.slice(0,n);if(smallestSquare(w))return null;
  let spectrum=[];for(let i=1;i<n-1;i++)spectrum.push(smallestSquare(w.slice(0,i)+w.slice(i+1)));
  if(spectrum.every(Boolean)&&spectrum.some(x=>x>1))return {n,spectrum};
 }
 return null;
}
function audit(){
 const byLength={},seen={},examples={};let count=0,squarefree6=0,relabel=0;
 for(let i=0;i<19683;i++){
  const w=i.toString(3).padStart(9,'0'),f=scan(w);
  if(!smallestSquare(w.slice(0,6)))squarefree6++;
  if(JSON.stringify(f)!==JSON.stringify(scan([...w].map(x=>(+x+1)%3).join(''))))relabel++;
  if(f){count++;byLength[f.n]=(byLength[f.n]||0)+1;examples.first??={w,wPrefix:w.slice(0,f.n),...f};}
  if(smallestSquare(w.slice(0,6)))continue;
  const key=[...w.slice(0,6)].sort().join('');
  const q={w,closeAt6:f?.n===6};if(seen[key]&&seen[key].closeAt6!==q.closeAt6)examples.sameBag??=[seen[key],q];
  seen[key]=q;
 }
 return {count,squarefree6,byLength,relabel,examples};
}

console.log(JSON.stringify(audit(),null,2));
