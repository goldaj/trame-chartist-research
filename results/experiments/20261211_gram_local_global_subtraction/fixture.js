function run(){
 const m=[1,3,4],g=[0],W=8;
 for(let n=1;n<=4*W;n++){
  const s=new Set(m.filter(q=>q<=n).map(q=>g[n-q]));
  let x=0;while(s.has(x))x++;g.push(x);
 }
 let closes=0,noGuard=0,parityControl=0,withoutIndividualLoss=0,hist={},witness=null;
 for(let i=0;i<4**W;i++){
  const w=Array.from({length:W},(_,j)=>1+((i>>(j*2))&3)),h=[0,0,0];let prev=false,p=0,k=0,z=0;
  for(let n=1;n<=W;n++){
   h[(n-1)%3]+=w[n-1];
   const total=h[0]+h[1]+h[2],parts=h.map(v=>g[v]),x=parts[0]^parts[1]^parts[2],vv=g[total]>0;
   if(n>=4&&!z&&x===0&&vv)z=n;
   if(n>=4&&!p&&x===0&&(total&1))p=n;
   if(n>=4&&!k&&prev&&x===0&&vv){
    k=n;withoutIndividualLoss+=parts.every(x=>x>0);if(witness===null)witness={w:w.slice(0,n),h:[...h],parts,pooled:g[total]};
   }
   prev=x>0&&vv;
  }
  if(k){closes++;hist[k]=(hist[k]??0)+1;}
  noGuard+=z>0;parityControl+=p>0;
 }
 return {words:4**W,closes,noGuard,parityControl,withoutIndividualLoss,hist,witness};
}
console.log(JSON.stringify(run()));
