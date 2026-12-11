function occ(w,a,b){
 if(a!==b){let v=0;for(let i=1;i<w.length;i++)if(w[i-1]===a&&w[i]===b)v++;return v;}
 let v=0,m=0;
 for(let a0 of [...w,-1]){if(a0===a)m++;else{v+=m>>1;m=0;}}
 return v;
}
const digits=(n,k)=>Array.from({length:k},()=>{const v=n%3;n=(n-v)/3;return v});
const seq=w=>w.reduce((a,b,i)=>a+b*3**i,0);
function audit(){
 const unique=new Map(),res={},validByTrain={},trainKinds={};
 let anyRepeats=0,closures=0,onceTrained=0,hom=0;
 for(let k=4;k<=6;k++){
  const accepted=[];
  for(let n=0;n<3**k;n++){
   const w=digits(n,k),score=Array.from({length:9},(_,p)=>occ(w,(p/3)|0,p%3));
   const hi=Math.max(...score);
   if(hi<2||score.filter(n=>n===hi).length!==1)continue;
   const p=score.indexOf(hi),a=(p/3)|0,b=p%3;
   accepted.push(seq([...w,a,b,a,b]));trainKinds[k]=(trainKinds[k]??0)+1;
  }
  validByTrain[k]=accepted.length;
  unique.set(k,new Set(accepted));
 }
 for(let z=0;z<3**10;z++){
  const w=digits(z,10);let found=false,rep=false;
  for(let k=4;k<=6;k++){
   const tail=w.slice(k,k+4);
   if(tail[0]===tail[2]&&tail[1]===tail[3])rep=true;
   if(!found&&unique.get(k).has(z%(3**(k+4)))){
    found=true;closures++;res[k+4]=(res[k+4]??0)+1;
    if(tail[0]===tail[1])hom++;
   }
  }
  if(rep)anyRepeats++;
 }
 if(closures!==531)throw Error("first boundary changed");
 return {closures,histogram:res,all_repetitive_tails:anyRepeats,accepted_prefix_per_train_size:validByTrain,homogeneous_tail_among_accepted:hom};
}
console.log(JSON.stringify(audit(),null,2));