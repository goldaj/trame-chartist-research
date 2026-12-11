function run(){
function minimal(w,n){
 for(let q=0;q<=n;q++){
  alpha:for(let pars=0;pars<(1<<q);pars++){
   for(let i=q;i<n;i++){
    let pred=0;
    for(let d=0;d<q;d++)if(pars>>d&1)pred^=(w>>(i-1-d))&1;
    if(pred!==((w>>i)&1))continue alpha;
   }
   return q;
  }
 }
 throw Error('unreachable');
}

function solvable(w,n,q){
 const bases=[];const mask=(1<<q)-1;
 for(let i=q;i<n;i++){
  let bits=((w>>i)&1)<<q;
  for(let k=0;k<q;k++)bits|=((w>>(i-1-k))&1)<<k;
  for(let k=0;k<q;k++)if((bits>>k)&1){
   if(bases[k])bits^=bases[k];
   else{bases[k]=bits;break;}
  }
  if(!(bits&mask)&&(bits>>q))return false;
 }
 return true;
}
let checked=0,ranks=0,jumps=0,big=0,byJump={};
for(let w=0;w<256;w++){
 let prev=0;
 for(let n=1;n<=8;n++){
  let least=null;
  for(let q=0;q<=n;q++){ranks++;if(solvable(w,n,q)&&least===null)least=q;}
  checked++;if(least!==minimal(w,n))throw Error('rank mismatch');
  if(least>prev){
    jumps++;if(least-prev>=2)big++;
    if(least!==n-prev)throw Error('jump identity');
    byJump[least-prev]=(byJump[least-prev]??0)+1;
  }
  prev=least;
 }
}
return {checked,ranks,jumps,big,byJump};
}
console.log(JSON.stringify(run()));
