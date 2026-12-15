// Run with Node.js. Factorial probability fixture, no market inputs.
const past=[20,40,60],now=[20,30,40,50,60];
const hist=past.flatMap(a=>past.flatMap(b=>past.map(c=>[a,b,c])));
const med=hist.map(h=>h.slice().sort((a,b)=>a-b)[1]);
const rows=hist.flatMap((_,i)=>now.map(p=>({p: p/100, raw:p-40, rolling:p-med[i], shifted:p-med[(i+1)%med.length]})));
const stats={};
for(const key of ['raw','rolling','shifted']){
 let votes=0,changed=0,inversions=0,ties=0,brokeTies=0,strict=0,good=0,M=0,upOK=0,downOK=0,up=0,down=0;
 for(let i=0;i<rows.length;i++){
  const a=rows[i],sign=a[key]>0;
  votes+=sign;changed+=(sign!==(a.raw>0));up+=a.p;down+=1-a.p;
  upOK+=sign?a.p:0;downOK+=sign?0:1-a.p;
  for(let j=0;j<rows.length;j++){
   const b=rows[j],dy=a[key]-b[key],dx=a.raw-b.raw;
   if(i<j){
    strict+=Number(dx!==0);
    inversions+=Number(dx*dy<0);
    ties+=Number(dx!==0&&dy===0);
    brokeTies+=Number(dx===0&&dy!==0);
   }
   const mass=a.p*(1-b.p);M+=mass;good+=mass*(dy>0?1:dy===0?.5:0);
  }
 }
 stats[key]={votes,changed,strict,inversions,ties,brokeTies,auc:good/M,ba:.5*(upOK/up+downOK/down)};
}
if(!(stats.raw.votes===stats.rolling.votes&&stats.rolling.votes===stats.shifted.votes))throw Error('budget');
if(Math.abs(stats.rolling.auc-stats.shifted.auc)>1e-12||Math.abs(stats.rolling.ba-stats.shifted.ba)>1e-12)throw Error('independence');
console.log(JSON.stringify({n:rows.length,stats},null,2));
