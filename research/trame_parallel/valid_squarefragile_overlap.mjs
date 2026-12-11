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
const selected=[];for(let i=0;i<19683;i++){const w=i.toString(3).padStart(9,'0');if(scan(w))selected.push(w);}
if(selected.length!==180)throw Error('wrong fixture');
const base=selected.length/19683,rows=[];
for(let lag=1;lag<=9;lag++){
 let pairs=0;for(let a of selected)for(let b of selected)if(a.slice(lag)===b.slice(0,9-lag))pairs++;
 const probability=pairs/(selected.length*3**lag),ratio=probability/base;
 rows.push({lag,pairs,probability,ratio});
}
if(rows.at(-1).probability!==base)throw Error('independence control');
return {base,rows};
}

console.log(JSON.stringify(audit(),null,2));
