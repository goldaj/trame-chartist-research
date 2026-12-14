'use strict';
const fs=require('node:fs'),crypto=require('node:crypto'),assert=require('node:assert/strict');
const src=fs.readFileSync(process.argv[2]);
assert.equal(crypto.createHash('sha1').update('blob '+src.length+'\0').update(src).digest('hex'),'2b603d1842199751c833d149f18c5237a5764c9d');
function solve(row){
 const n=row.n,m=row.native_mask,e=m.repairs+m.misses_common;
 const candidates=[];
 for(let a=1;a<=n/2;a++){
   const b=n-a,w0=.5/a,w1=.5/b, dw=w0-w1;
   if(!dw) {assert.ok(Math.abs((1-row.reference)-e*w1)>5e-11); continue;}
   const err=Math.round((1-row.reference-e*w1)/dw);
   const rep=Math.round((m.oracle-row.reference-m.repairs*w1)/dw);
   if(err<0||err>a||e-err<0||e-err>b||rep<0||rep>err||m.repairs-rep<0||m.repairs-rep>e-err)continue;
   if(Math.abs(err*w0+(e-err)*w1-(1-row.reference))>5e-11
      ||Math.abs(rep*w0+(m.repairs-rep)*w1-(m.oracle-row.reference))>5e-11) continue;
   const good=[a-err,b-e+err],repair=[rep,m.repairs-rep],same=m.opportunities-m.repairs;
   function first(p,worst){
     for(let k=1;k<=m.opportunities;k++){
       const harm=Math.ceil(p*k),r=k-harm;
       if(harm>same||r>m.repairs)continue;
       const r0=Math.min(r,repair[0]);
       const h0=worst?Math.min(good[0],harm):Math.max(0,harm-good[1]);
       const score=row.reference+(r0-h0)*w0+((r-r0)-(harm-h0))*w1;
       if(score+1e-14>=.6)return {changes:k,repairs:r,harms:harm,score};
     }
     return null;
   }
   candidates.push({class_sizes:[a,b],errors:[err,e-err],repairs:repair,
      one_class:[row.reference+rep*w0,row.reference+(m.repairs-rep)*w1],
      budgets:[0,.1,.25,.5].map(p=>({p,best:first(p,false),worst:first(p,true)}))});
 }
 return candidates;
}
const aggregate=JSON.parse(src);
console.log(JSON.stringify(Object.fromEntries(Object.entries(aggregate).map(([h,row])=>[h,solve(row)])),null,2));
