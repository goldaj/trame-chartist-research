'use strict';
function ok(c){if(!c)throw Error('assertion')}
const equal=(a,b)=>JSON.stringify(a)===JSON.stringify(b);
function replay(c,y,d,mode='seal',permuted=false){
 const bank=[[1,1],[1,1]], seen=new Set(), hist=[];
 let wrong=0,early=0;
 for(let t=0;t<c.length;t++){
  let due=d.map((delay,id)=>({id,at:id+(mode==='fast'?1:delay)})).filter(e=>e.at===t);
  if(permuted)due=[...due].reverse().concat(due);
  for(const {id} of due){
   if(seen.has(id))continue;
   seen.add(id);
   const cid=mode==='current'?c[t]:c[id];
   if(cid!==c[id])wrong++;
   if(id+d[id]>t)early++;
   bank[cid][y[id]]++;
  }
  hist.push([...bank[c[t]]]);
 }
 return {hist,wrong,early};
}
const digits=(n,b)=>Array.from({length:4},()=>{const x=n%b;n=Math.floor(n/b);return x});
const p1=k=>k[1]/(k[0]+k[1]);
function main(){
 let paths=0, predictions=0, wrong=0,early=0,casesWrong=0,casesEarly=0,deltaWrong=0,deltaEarly=0,causalChecks=0,duplicateBatchChecks=0;
 for(let a=0;a<16;a++)for(let b=0;b<16;b++)for(let j=0;j<81;j++){
  const c=digits(a,2),y=digits(b,2),d=digits(j,3).map(n=>n+1);
  const x=replay(c,y,d), L=replay(c,y,d,'current'), F=replay(c,y,d,'fast');
  ok(x.wrong===0&&x.early===0);
  ok(equal(x,replay(c,y,d,'seal',true)));
  duplicateBatchChecks++;
  for(let k=0;k<4;k++){
   const change=y.slice();change[k]^=1;
   const until=k+d[k];
   ok(equal(x.hist.slice(0,until),replay(c,change,d).hist.slice(0,until)));
   causalChecks++;
   deltaWrong+=Number(p1(x.hist[k])!==p1(L.hist[k]));
   deltaEarly+=Number(p1(x.hist[k])!==p1(F.hist[k]));
  }
  wrong+=L.wrong;early+=F.early;
  casesWrong+=Number(L.wrong>0);casesEarly+=Number(F.early>0);
  paths++;predictions+=4;
 }
 const c=[0,1,1,0],y=[1,0,1,0],d=[2,2,1,1];
 return {paths,predictions,wrong_bucket_admissions:wrong,early_admissions:early,paths_wrong:casesWrong,paths_early:casesEarly,prediction_probability_diff_current:deltaWrong,prediction_probability_diff_fast:deltaEarly,causalChecks,duplicateBatchChecks,example:{c,y,d,correct:replay(c,y,d),current:replay(c,y,d,'current'),fast:replay(c,y,d,'fast')}};
}

console.log(JSON.stringify(main(),null,2));
