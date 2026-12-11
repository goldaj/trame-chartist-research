function smallestSquare(word) {
 for(let k=1;2*k<=word.length;k++) for(let i=0;i+2*k<=word.length;i++)
   if(word.slice(i,i+k)===word.slice(i+k,i+2*k))return k;
 return 0;
}
function scanStrict(word){
 for(let n=6;n<=word.length;n++){
  const w=word.slice(0,n);if(smallestSquare(w))return null;
  let spectrum=[];for(let i=1;i<n-1;i++)spectrum.push(smallestSquare(w.slice(0,i)+w.slice(i+1)));
  if(spectrum.every(Boolean)&&spectrum.some(x=>x>1))return {n,spectrum};
 }
 return null;
}
function scan(word){
 for(let n=6;n<=word.length;n++){
  const w=word.slice(0,n);if(smallestSquare(w))return null;
  let spectrum=[];for(let i=1;i<n-1;i++)spectrum.push(smallestSquare(w.slice(0,i)+w.slice(i+1)));
  if(spectrum.filter(x=>x===0).length===1&&spectrum.some(x=>x>1))return {n,spectrum,survivor:spectrum.indexOf(0)+1};
 }
 return null;
}
function audit(){
const counts={closed:0,strict:0,both:0,relabel:0},byLength={},pos={},examples={},seen={};
for(let i=0;i<19683;i++){
 const w=i.toString(3).padStart(9,'0'),f=scan(w),r=scanStrict(w);
 counts.closed+=!!f;counts.strict+=!!r;counts.both+=!!(f&&r);
 if(JSON.stringify(f)!==JSON.stringify(scan([...w].map(x=>(+x+1)%3).join(''))))counts.relabel++;
 if(f){
  byLength[f.n]=(byLength[f.n]||0)+1;pos[f.survivor]=(pos[f.survivor]||0)+1;examples.survivor??={word:w.slice(0,f.n),...f};
  const key=JSON.stringify([f.n,[...w.slice(0,f.n)].sort().join(''),[...f.spectrum].sort().join('')]);
  const old=seen[key];
  if(old&&old.survivor!==f.survivor)examples.sameBagDifferentPosition??=[old,{word:w.slice(0,f.n),...f}];
  seen[key]={word:w.slice(0,f.n),...f};
 }
}
if(counts.strict!==180)throw Error('control mismatch');
return {counts,byLength,pos,examples};
}

console.log(JSON.stringify(audit(),null,2));
