function closed(w) {
  let k=0,v=new Int16Array(w.length),weak=0,strong=0,min=0;
  for(let j=1;j<w.length;j++){
    for(let i=0;i<j;i++){const s=Math.sign(w[j]-w[i]);k+=s;v[i]+=s;v[j]+=s;}
    const d=Math.sign(w[j]-w[0]);if(j<3||!d||d*k>=0)continue;
    if(!weak)weak=j+1;
    let m=Infinity;for(let i=0;i<=j;i++)m=Math.min(m,-d*(k-v[i]));
    if(m>0){strong=j+1;min=m;break;}
  }
  return [weak,strong,min];
}
function grid(k,n) {
 const N=k**n,w=Array(n).fill(0),hist={},margins={},weak={},gap={};let err=0;
 for(let a=0;a<N;a++){let x=a;for(let j=0;j<n;j++){w[j]=x%k;x=Math.floor(x/k);}
 let v=closed(w),t=closed(w.map(i=>k-1-i));if(v.join()!=t.join())err++;
 weak[v[0]]=(weak[v[0]]||0)+1;hist[v[1]]=(hist[v[1]]||0)+1;
 if(v[1]){margins[v[2]]=(margins[v[2]]||0)+1;gap[v[1]-v[0]]=(gap[v[1]-v[0]]||0)+1;}}
 return {k,n,N,weak,hist,margins,gap,err};
}
function audit(){return [[3,7],[3,9],[5,7],[5,8]].map(([k,n])=>grid(k,n));}

console.log(JSON.stringify(audit(),null,2));
