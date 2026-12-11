// node budget.cjs h1.json d1.json h1_capacity.json d1_capacity.json
const fs=require('node:fs'),assert=require('node:assert/strict');
const [h,d,hb,db]=process.argv.slice(2).map(p=>JSON.parse(fs.readFileSync(p,'utf8')));
const x=hb.cases.ethbtc, hf=h.full,df=d.full;
const raw=x.support/(2*(x.ceiling-hf.scores.cut.ba)), hr=Math.round(raw);
assert.ok(Math.abs(raw-hr)<1e-6&&hr<hf.n/2);
const minors=new Set(db.scenarios.flatMap(s=>s.cases.map(o=>{assert.equal(o.n0+o.n1,df.n);return Math.min(o.n0,o.n1)})));
assert.equal(minors.size,1);
const [dr]=minors;
function bounds(q,baseline,n){
 const b=q.scores[baseline].ba;
 const groups=[['zec_now'],['zec_lag3'],['zec_now','zec_lag3'],['zec_now','zec_lag3','btc6']];
 return {n:q.n,minority:n,base:b,min_required:Math.ceil(2*n*(.6-b)),
 cases:groups.map(arms=>{const fixes=arms.reduce((a,k)=>a+q.scores[k].fixes,0);
 return {arms,fixes_upper:fixes,ceiling:b+fixes/(2*n)};})};
}
console.log(JSON.stringify({h1:bounds(hf,'cut',hr),d1:bounds(df,'twin',dr)},null,2));
