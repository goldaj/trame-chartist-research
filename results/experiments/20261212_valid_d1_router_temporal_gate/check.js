const day=86400, embargo=20*day, cutoff=1640995200;
const hash=x=>typeof x==="string"&&/^[a-f0-9]{64}$/.test(x);
function check(r, routerCut=null){
 const keys=["origin","target","featureKnown","issued","fitMaxTarget","fitLabelKnown","fitFinished","foldFirst","foldAfter"];
 if(!keys.every(k=>Number.isSafeInteger(r[k])))return "missing-time";
 if(r.origin%day||r.target!==r.origin+day||r.target>=cutoff)return "bad-horizon";
 if(!hash(r.recipeHash)||!hash(r.modelHash)||!hash(r.splitHash))return "missing-hash";
 if(typeof r.candidate!=="string"||!r.candidate||!Number.isFinite(r.p)||r.p<0||r.p>1)return "bad-value";
 if(!(r.foldFirst<=r.origin&&r.origin<r.foldAfter))return "out-of-fold";
 if(!(r.fitMaxTarget<=r.fitLabelKnown&&r.fitLabelKnown<r.foldFirst-embargo&&r.fitLabelKnown<=r.fitFinished&&r.fitFinished<=r.issued))return "candidate-fit";
 if(!(r.featureKnown<=r.issued&&r.issued<=r.origin))return "candidate-clock";
 if(routerCut!==null&&(!Number.isSafeInteger(routerCut)||!Number.isSafeInteger(r.resolved)||r.resolved<r.target||r.resolved>=routerCut-embargo))return "router-embargo";
 return "pass";
}
function prefix(rows, a){
 const have=new Set();
 return rows.filter(r=>r.origin<=a).map(r=>{
   const k=r.candidate+"|"+r.origin;
   if(have.has(k))return "duplicate";
   have.add(k); return check(r);
 });
}
let o=1577836800,h="1".repeat(64),c=o+days(45);
function days(n){return n*day}
const r={candidate:"A",origin:o,target:o+day,featureKnown:o-60,issued:o-30,fitMaxTarget:o-days(32),fitLabelKnown:o-days(31),fitFinished:o-days(30),foldFirst:o-days(5),foldAfter:o+days(7),recipeHash:h,modelHash:h,splitHash:h,p:.51,resolved:o+day};
const cases=[
 [r,c,"pass"],
 [{...r,fitMaxTarget:undefined},c,"missing-time"],
 [{...r,target:r.target+1},c,"bad-horizon"],
 [{...r,origin:cutoff-day,target:cutoff},null,"bad-horizon"],
 [{...r,splitHash:""},c,"missing-hash"],
 [{...r,p:Infinity},c,"bad-value"],
 [{...r,foldFirst:o+day},c,"out-of-fold"],
 [{...r,fitMaxTarget:o-days(20),fitLabelKnown:o-days(19)},c,"candidate-fit"],
 [{...r,featureKnown:o+1},c,"candidate-clock"],
 [{...r,issued:o+1},c,"candidate-clock"],
 [{...r,resolved:c-embargo},c,"router-embargo"],
 [{...r,resolved:r.target-1},c,"router-embargo"]
];
const counts={};
for(const [v,a,want] of cases){
 const got=check(v,a);if(got!==want)throw Error(got+" "+want);
 counts[got]=(counts[got]??0)+1;
}
const dup=prefix([r,r],o);if(dup.join(",")!=="pass,duplicate")throw Error("duplicate");
const future={...r,origin:o+day,p:NaN};
if(prefix([r,future],o).join(",")!=="pass")throw Error("prefix");
console.log(JSON.stringify({fixtures:cases.length+2,counts,duplicate:dup[1],prefix_unchanged:true}));
