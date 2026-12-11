function occ(w,a,b,i,j,skip){
 let n=0;
 for(;i+1<j;i++)if(w[i]===a&&w[i+1]===b){n++;i+=+skip;}
 return n;
}
function best(w,i,j,skip){
 let high=0,k=-1,unique=false;
 for(let q=0;q<9;q++){
  const n=occ(w,Math.floor(q/3),q%3,i,j,skip);
  if(n>high){high=n;k=q;unique=true;}else if(n===high)unique=false;
 }
 return unique&&high>=2?k:-1;
}
function cuts(w){
 let res=[0,0,0,0,0];
 for(let n=8;n<=w.length;n++){
  const m=n-4,p=best(w,0,m,true),q=best(w,0,m,false),look=best(w,0,n,true);
  const recentCopy=w.slice(0,m).reverse();
  const r=best(recentCopy,0,m,true);
  const test=(k,i)=>k>=0&&occ(w,Math.floor(k/3),k%3,i,n,true)>=2;
  const hit=[test(p,m),test(q,m),test(look,m),test(r,m),p>=0&&occ(w,Math.floor(p/3),p%3,m,n,true)>=1];
  hit.forEach((v,i)=>{if(v&&!res[i])res[i]=n;});
 }
 return res;
}
function sweep(){
 const names=["main","overlap","lookahead_selection_witness","reverse_train","weak_tail"],w=Array(10).fill(0);
 const total=3**10, hist={},n={},d={},example={};
 names.forEach(k=>{n[k]=0;d[k]=0});
 for(let a=0;a<total;a++){
  let b=a;for(let i=0;i<10;i++){w[i]=b%3;b=Math.floor(b/3);}
  const c=cuts(w);c.forEach((v,i)=>{if(v)n[names[i]]++;if(v!==c[0]){d[names[i]]++;if(c[0]&&example[names[i]]===undefined)example[names[i]]=w.slice();}});
  if(c[0])hist[c[0]]=(hist[c[0]]??0)+1;
 }
 return {total,n,d,hist,example};
}
console.log(JSON.stringify(sweep(),null,2));