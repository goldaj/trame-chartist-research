function check(){
const ID=[0,1,2],same=(a,b)=>a.every((x,j)=>x===b[j]),mod=x=>(x%3+3)%3;
const trans=(p,x)=>x===0?[p[1],p[0],p[2]]:[p[0],p[2],p[1]];
const n={evenAxisWords:0,oddAxisWords:0,signedWords:0,firstReturns:0,nontrivial:0};
function rec(w,p,d){
 if(w.length%2===0){
   const b=w.reduce((acc,k,i)=>acc+(i%2===1?k:-k),0);
   let pairs=0;for(let i=0;i<w.length;i+=2)pairs+=w[i+1]-w[i];
   if(b!==pairs||!same(p,ID.map(x=>mod(x+b))))throw Error("rhythm mismatch");
   n.evenAxisWords++;
 }else{
   if(p.filter((x,j)=>x===j).length!==1)throw Error("odd word did not reflect");
   n.oddAxisWords++;
 }
 if(d===16)return;
 for(let k=0;k<2;k++)rec([...w,k],trans(p,k),d+1);
}
rec([],ID,0);
const xy=[[1,0],[-1,0],[0,1],[0,-1]];
function closed(w,p,x,y,b){
 if(w.length>0){
   n.signedWords++;
   if(x===0&&y===0){
     if(w.length%2!==0||!same(p,ID.map(i=>mod(i+b))))throw Error("first-return mismatch");
     n.firstReturns++;if(b%3!==0)n.nontrivial++;return;
   }
 }
 if(w.length===8)return;
 for(const [k,[a,c]] of xy.entries()){
  const ax=Math.floor(k/2);closed([...w,k],trans(p,ax),x+a,y+c,b+(w.length%2===1?ax:-ax));
 }
}
closed([],ID,0,0,0);
return n;
}
console.log(JSON.stringify(check(), null, 2));
