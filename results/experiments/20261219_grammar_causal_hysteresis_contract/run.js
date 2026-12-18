// Run with Node.js. This is a market-data-free grammar causality fixture.
function tokenize(a,initial=0){
 let last=initial,start=0,p=0,out=[];
 for(let i=0;i<a.length;i++){
  p+=a[i];
  const s=Math.sign(p),barrier=s!==0&&Math.abs(p)>=(last===s?3:2);
  if(barrier||i-start===4){
   out.push({start,end:i+1,net:p,old:last,why:barrier?"barrier":"cap"});
   last=s; p=0; start=i+1;
  }
 }
 return out;
}
function fixed(a){
 return Array.from({length:Math.floor(a.length/5)},(_,k)=>5*(k+1));
}
function check(a,o){
 let start=0,sign=0;
 for(const x of o){
  if(x.start!==start||x.end-x.start<1||x.end-x.start>5||x.old!==sign)throw Error("boundary");
  for(let n=start+1;n<=x.end;n++){
   const k=a.slice(start,n).reduce((u,v)=>u+v,0);
   const upper=sign===1?3:2,lower=sign===-1?-3:-2;
   const hit=k>=upper||k<=lower;
   if(n<x.end && (hit||n-start===5))throw Error("late token");
   if(n===x.end && (k!==x.net||x.why!==(hit?"barrier":"cap")||(!hit&&n-start!==5)))throw Error("illegal reason");
  }
  start=x.end;sign=Math.sign(x.net);
 }
 for(let n=start+1;n<=a.length;n++){
  const k=a.slice(start,n).reduce((u,v)=>u+v,0);
  if(k>=(sign===1?3:2)||k<=(sign===-1?-3:-2)||n-start===5)throw Error("missing token");
 }
}
function run(){
 let words=0,prefixes=0,tokens=0,changed=0,barriers=0;
 for(let id=0;id<3**8;id++){
  let a=[],x=id;
  for(let j=0;j<8;j++){a.push(x%3-1);x=Math.floor(x/3);}
  const full=tokenize(a);check(a,full);words++;tokens+=full.length;
  barriers+=full.filter(x=>x.why==="barrier").length;
  if(JSON.stringify(full.map(x=>x.end))!==JSON.stringify(fixed(a)))changed++;
  for(let n=0;n<=a.length;n++){
   const b=a.slice(0,n),pre=tokenize(b);check(b,pre);
   if(JSON.stringify(pre)!==JSON.stringify(full.filter(x=>x.end<=n)))throw Error("leakage");
   prefixes++;
  }
 }
 const suffix=[-1,-1,-1,0,0];
 const positive=tokenize([1,1,...suffix])[1].end-2;
 const negative=tokenize([-1,-1,...suffix])[1].end-2;
 if(positive!==2||negative!==3)throw Error("no witness");
 return {words,prefixes,tokens,barriers,cap_tokens:tokens-barriers,words_with_boundaries_different_from_fixed:changed,
   witness:{suffix,after_positive:positive,after_negative:negative}};
}
console.log(JSON.stringify(run(),null,2));
