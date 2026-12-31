function run(raw){
const A=(x,m)=>{if(!x)throw Error(m)},eq=(x,y)=>JSON.stringify(x)===JSON.stringify(y);
let hash=0xcbf29ce484222325n;for(let i=0;i<raw.length;i++)hash=((hash^BigInt(raw.charCodeAt(i)))*0x100000001b3n)&0xffffffffffffffffn;A(hash.toString(16)==="8bc16902c74ab2e0","hash");
const rows=raw.trimEnd().split("\n").slice(1).map(l=>{let a=l.split(",");return {d:Date.parse(a[0].replace(" ","T")),o:Math.round(Number(a[1])*100),h:Math.round(Number(a[2])*100),l:Math.round(Number(a[3])*100),c:Math.round(Number(a[4])*100)}});
A(rows.length===3653&&rows[0].d===Date.UTC(2012,0,1)&&rows.at(-1).d===Date.UTC(2021,11,31),"dates");A(rows.every((r,i)=>Number.isSafeInteger(r.c)&&r.c>0&&(!i||r.d-rows[i-1].d===86400000)),"grid");
const sum=x=>x.reduce((a,b)=>a+b,0),ret=(rs,i)=>{let diff=rs[i].c-rs[i-1].c,q=Math.round(Math.abs(diff)*1e6/rs[i-1].c);return Math.sign(diff)*Math.max(diff===0?0:1,q)};
const names=["LAST","COUNT8","ORIGIN-CLOSE","ORIGIN-CLOSE-ROT","ORIGIN-OPEN","ORIGIN-OPEN-ROT","ORIGIN-CONFLICT","ORIGIN-CONFLICT-ROT"],sizes=[2,18,...Array(6).fill(10)];
function bucket(p,l,h){
 A(l<=h,"range");
 if(p<l)return 0;if(p>h)return 4;if(l===h)return 2;
 return 3*(p-l)<h-l?1:3*(p-l)>2*(h-l)?3:2;
}

function classify(p,o,c){return Math.sign(c-p)*Math.sign(c-o)<0?Math.sign(c-p):0}
let triples=0,conflictFixtures=0;
for(let p=0;p<5;p++)for(let o=1;o<=3;o++)for(let c=1;c<=3;c++){
 let x=classify(p,o,c),strict=(p<c&&c<o)?1:(o<c&&c<p)?-1:0;
 A(x===strict,"strict straddle");A(x===0||Math.abs(p-o)>=2,"ordinal gap");
 A(classify(4-p,4-o,4-c)===-x,"reflection");triples++;conflictFixtures+=+(x!==0)
}
function diag(rs,i){let a=rs.slice(i-7,i+1),p=a.map((r,j)=>bucket(rs[i-8+j].c,r.l,r.h)),o=a.map(r=>bucket(r.o,r.l,r.h)),c=a.map(r=>bucket(r.c,r.l,r.h)),r=[...p.slice(1),p[0]];
 let summarize=q=>{let terms=q.map((v,j)=>classify(v,o[j],c[j]));return [sum(terms),terms.filter(v=>v!==0).length,q.filter((v,j)=>Math.abs(v-o[j])>=2).length,q.filter((v,j)=>v===o[j]).length]}
 return [summarize(p),summarize(r)];
}
let cases=[],prefix=0;for(let i=32;i<rows.length-1;i++){let d=diag(rows,i);if(i%31===0){A(eq(d,diag(rows.slice(0,i+1),i)),"prefix");prefix++}cases.push({d:rows[i+1].d,i,v:d})}
let windows=[];
for(let lo=2015;lo<=2020;lo++){let hi=lo===2020?2022:lo+1,bound=Date.UTC(lo-1,0,1),start=Date.UTC(lo,0,1),end=Date.UTC(hi,0,1);let sets=[cases.filter(x=>x.d<bound),cases.filter(x=>x.d>=bound&&x.d<start),cases.filter(x=>x.d>=start&&x.d<end)];let summarize=(items,idx)=>{
 let n=items.length,periods=items.flatMap(x=>[x.v[idx]]),days=new Set(items.flatMap(x=>Array.from({length:8},(_,j)=>x.i-7+j))),unique=[...days].map(k=>{let r=rows[k];let p=bucket(rows[k-1].c,r.l,r.h),o=bucket(r.o,r.l,r.h),c=bucket(r.c,r.l,r.h);return [classify(p,o,c),Math.abs(p-o)>=2,p===o]});
 return {n,termCount:8*n,strictStraddles:sum(periods.map(x=>x[1])),gapGE2:sum(periods.map(x=>x[2])),equalPO:sum(periods.map(x=>x[3])),originsWithConflict:periods.filter(x=>x[1]>0).length,originsNetNonzero:periods.filter(x=>x[0]!==0).length,uniqueActualDays:idx===0?{n:unique.length,straddles:unique.filter(x=>x[0]!==0).length,gapGE2:unique.filter(x=>x[1]).length,equalPO:unique.filter(x=>x[2]).length}:null}
 };windows.push({lo,hi,partitions:sets.map(x=>[summarize(x,0),summarize(x,1)])})}
return{triples,conflictFixtures,prefix,windows}
}
if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(run(require("fs").readFileSync(process.argv[2],"utf8")),null,2));
