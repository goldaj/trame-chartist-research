const run=()=>{
function words(a,n){return n===0?[[]]:words(a,n-1).flatMap(w=>a.map(x=>[...w,x]));}
function replay(w,k){
 const hist=[2,2,2], counts=[[1,1],[1,1],[1,1]], ledger=[];let last=2;
 function med(x){return x.slice(-3).sort((a,b)=>a-b)[1];}
 for(const a of w){
  const guess=Number(counts[last][1]>counts[last][0]);
  const q=k===0?2:med(hist);
  hist.push(a);
  const target=Number(a>(k===2?med(hist):q));
  ledger.push([guess,target,q]);
  counts[last][target]++;last=target;
 }return ledger;
}
const stats={};const f={adapt_vs_fixed:0,inclusive_vs_adapt:0,loss_one:0,gain_one:0,guess_same_label_change:0};
for(let k=0;k<3;k++)stats[k]={n:0,ones:0,hits:0,pred1:0};
for(const w of words([1,2,4],7)){const a=[0,1,2].map(k=>replay(w,k));
 for(let k=0;k<3;k++)for(let j=0;j<w.length;j++){
   const [P,Y,h]=a[k][j];const m=stats[k];m.n++;m.ones+=Y;m.hits+=P===Y;m.pred1+=P;
   if(k===1){const prefix=replay(w.slice(0,j),k);
     if(JSON.stringify(prefix)!==JSON.stringify(a[k].slice(0,j)))throw Error("prefix changed");
     const alt=w.slice();alt[j]=alt[j]===4?1:4;
     if(JSON.stringify(replay(alt,k)[j].filter((_,i)=>i!==1))!==JSON.stringify([P,h]))throw Error("target leaked into forecast");
     f.adapt_vs_fixed+=Number(Y!==a[0][j][1]);const G=a[2][j];
     f.inclusive_vs_adapt+=Number(Y!==G[1]);f.loss_one+=Number(Y>G[1]);f.gain_one+=Number(Y<G[1]);f.guess_same_label_change+=Number(Y!==G[1]&&P===G[0]);
   }
 }
}
if(!f.inclusive_vs_adapt||!f.loss_one)throw Error('missing counterexample');
return {stats,aliases:f,counterexample:{word:[1,4,4],adapt:replay([1,4,4],1),illegal:replay([1,4,4],2)}};
};
console.log(JSON.stringify(run(),null,2));
