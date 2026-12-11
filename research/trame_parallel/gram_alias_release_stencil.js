function tables(n){
 const words=Array.from({length:1<<n},(_,bits)=>Array.from({length:n},(_,i)=>(bits>>i)&1));
 const fine=w=>w.filter((_,i)=>i%3===0).join("");
 const coarse=(w,glide)=>w.flatMap((_,i)=>i>=2&&(glide||i%3===2)?[+(w[i]+w[i-1]+w[i-2]>=2)]:[]).join("");
 const fuzzy=w=>w.filter((_,i)=>i%3===1).join("");
 const projection=w=>[fine(w),coarse(w,true),fine(w)+"/"+coarse(w,true),fine(w)+"/"+coarse(w,false),fuzzy(w)+"/"+coarse(w,true)];
 const freq=Array.from({length:5},()=>new Map()),keys=words.map(projection);
 keys.forEach(f=>f.forEach((v,i)=>freq[i].set(v,(freq[i].get(v)??0)+1)));
 return keys.map(f=>f.map((v,i)=>freq[i].get(v)));
}
function audit(){
 const W=10,tt=Array.from({length:W+1},(_,n)=>tables(n));
 const counts={words:1<<W,joint:0,nonoverlap:0,shifted_fine:0,not_same_clock:0,distinct_from_nonoverlap:0};const diag={};const examples={};
 for(let w=0;w<1<<W;w++){
  let a=0,b=0,c=0;
  for(let n=4;n<=W;n++){
   const [f,g,fg,ng,sg]=tt[n][w&((1<<n)-1)];
   if(fg===1&&f>1&&g>1&&!a)a=n;
   if(ng===1&&!b)b=n;
   if(sg===1&&!c)c=n;
  }
  if(a){counts.joint++;diag[a]=(diag[a]??0)+1;}
  if(b)counts.nonoverlap++;
  if(c)counts.shifted_fine++;
  if(a!==b){counts.distinct_from_nonoverlap++;if(a)examples.nonoverlap??=w;}
  if(a!==c){counts.not_same_clock++;if(a)examples.shifted??=w;}
 }
 return {counts,diag,examples};
}
console.log(JSON.stringify(audit(),null,2));