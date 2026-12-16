const fs=require('node:fs');
const compute=(a,b)=>{
 const take=(x,key)=>{
  const {test:n,truth_up:u}=x;const p=x.scores[key];
  const matches=[];
  for(let tp=0;tp<=u;tp++){
   const tn=n-u-(p.pred_up-tp);
   if(tn>=0&&tn<=n-u&&Math.abs(50*(tp/u+tn/(n-u))-p.ba)<1e-10)matches.push({tp,tn});
  }
  if(matches.length!==1)throw Error(key+': '+matches.length);
  return {...matches[0],n,u};
 };
 const scores={};
 for(const k of Object.keys(a.scores).filter(k=>k in b.scores)){
  const x=take(a,k),y=take(b,k),n=x.n+y.n,u=x.u+y.u,tp=x.tp+y.tp,tn=x.tn+y.tn;
  const ba=50*(tp/u+tn/(n-u));
  scores[k]={n,u,tp,tn,ba,avg_naive:(a.scores[k].ba+b.scores[k].ba)/2,
             brier:(x.n*a.scores[k].brier+y.n*b.scores[k].brier)/n};
 }
 return scores;
};
console.log(JSON.stringify(compute(...process.argv.slice(2).map(p=>JSON.parse(fs.readFileSync(p,'utf8')).D1)),null,2));
