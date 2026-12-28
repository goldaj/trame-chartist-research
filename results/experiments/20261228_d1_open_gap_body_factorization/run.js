function run(raw){
const A=(x,m)=>{if(!x)throw Error(m)};let h=0xcbf29ce484222325n;for(let i=0;i<raw.length;i++)h=((h^BigInt(raw.charCodeAt(i)))*0x100000001b3n)&0xffffffffffffffffn;A(h.toString(16)==="8bc16902c74ab2e0","hash");
function cents(s){A(/^\d+(?:\.\d{1,2})?$/.test(s),"decimal");let [a,b=""]=s.split(".");return 100*Number(a)+Number((b+"00").slice(0,2))}
const rows=raw.trimEnd().split("\n").slice(1).map(l=>{let a=l.split(",");return {d:Date.parse(a[0].replace(" ","T")),o:cents(a[1]),h:cents(a[2]),l:cents(a[3]),c:cents(a[4])}});A(rows.length===3653&&rows[0].d===Date.UTC(2012,0,1)&&rows.at(-1).d===Date.UTC(2021,11,31),"dates");A(rows.every((r,i)=>r.l>0&&r.l<=Math.min(r.o,r.c)&&Math.max(r.o,r.c)<=r.h&&(!i||r.d-rows[i-1].d===86400000)),"grid");
const sum=a=>a.reduce((x,y)=>x+y,0);function rng(seed){return()=>{seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return(seed>>>0)/4294967296}}



function fields(prev,o,hi,lo,c){
 let g=o-prev,b=c-o,r=hi-lo;A(g+b===c-prev&&lo<=Math.min(o,c)&&Math.max(o,c)<=hi,"net");
 return [Math.sign(g)+1,Math.sign(b)+1,Math.sign(Math.abs(g)-Math.abs(b))+1,g===0?0:4*Math.abs(g)<=r?1:Math.abs(g)<=r?2:3]
}
let fixtures=0;for(let p=1;p<=6;p++)for(let o=1;o<=6;o++)for(let c=1;c<=6;c++)for(let l=1;l<=6;l++)for(let h=1;h<=6;h++){if(l>Math.min(o,c)||h<Math.max(o,c))continue;let f=fields(p,o,h,l,c),z=fields(20-p,20-o,20-l,20-h,20-c);A(String(f)===String(fields(3*p+5,3*o+5,3*h+5,3*l+5,3*c+5)),"affine");A(String(z)===String([2-f[0],2-f[1],f[2],f[3]]),"mirror");fixtures++}
function at(t){let z=rows[t];return fields(rows[t-1].c,z.o,z.h,z.l,z.c)}
const cases=[];for(let t=3;t<rows.length-1;t++){let x=+(rows[t].c>rows[t-1].c),a=at(t),b=at(t-1);cases.push({d:rows[t+1].d,y:+(rows[t+1].c>rows[t].c),a,b,k:[x,3*x+a[0],3*x+a[1],9*x+3*a[0]+a[1],3*x+a[2],4*x+a[3],12*x+4*a[0]+a[3],3*x+b[0],9*x+3*b[0]+b[1],9*x+3*b[0]+a[1]]})}
let names=["LAST","GAP","BODY","JOINT","DOMINANCE","REL-RANGE","RANGE-JOINT","LAG-GAP","LAG-JOINT","LAG-GAP-FRESH-BODY"],sizes=[2,6,6,18,6,8,24,6,18,18];
function fit(xs,j){let f=[0,1].map(y=>{let a=Array(sizes[j]).fill(4/sizes[j]);for(let x of xs)if(x.y===y)a[x.k[j]]++;let n=sum(a);return a.map(v=>v/n)});return f[1].map((v,i)=>v/(v+f[0][i]))}
let out=[];for(let lo of [2015,2016,2017,2018,2019,2020]){let hi=lo===2020?2022:lo+1,tr=cases.filter(x=>x.d<Date.UTC(lo,0,1)),te=cases.filter(x=>x.d>=Date.UTC(lo,0,1)&&x.d<Date.UTC(hi,0,1));let probs=names.map((_,j)=>{let p=fit(tr,j);return te.map(x=>p[x.k[j]])}),y=te.map(x=>x.y),ix=y.map((_,i)=>i),dec=probs.map(p=>p.map(v=>+(v>.5)));let r=rng(20261228+lo);
function ba(v,ii){let n=[0,0],k=[0,0];for(let i of ii){n[y[i]]++;k[y[i]]+=v[i]}return(k[0]/n[0]+k[1]/n[1])/2}
let boots=Array.from({length:1000},()=>{let ii=[];while(ii.length<y.length){let k=Math.floor(r()*y.length);for(let z=0;z<30&&ii.length<y.length;z++)ii.push((k+z)%y.length)}return ii});
let results=names.map((name,j)=>{let ok=dec[j].map((v,i)=>+(v===y[i]));function cmp(b){let diff=ok.map((v,i)=>v-+(dec[b][i]===y[i])),bt=boots.map(ii=>ba(diff,ii)).filter(Number.isFinite).sort((a,b)=>a-b);return {delta:ba(diff,ix),raw_delta:sum(diff)/diff.length,lower:bt[Math.floor(bt.length*.05)],repairs:[0,1].map(k=>diff.filter((v,i)=>v===1&&y[i]===k).length),harms:[0,1].map(k=>diff.filter((v,i)=>v===-1&&y[i]===k).length),flips:dec[j].filter((v,i)=>v!==dec[b][i]).length}}return {name,train:tr.length,support:new Set(tr.map(x=>x.k[j])).size,ba:ba(ok,ix),balanced_nll:ba(probs[j].map((p,i)=>-Math.log(y[i]?p:1-p)),ix),vsLast:cmp(0),vsGap:cmp(1),vsBody:cmp(2),vsRel:cmp(5),vsLagGap:cmp(7),vsFreshBody:cmp(9)}});out.push({lo,hi,n:y.length,train:tr.length,gap_symbols:[0,1,2].map(k=>te.filter(x=>x.a[0]===k).length),range_symbols:[0,1,2,3].map(k=>te.filter(x=>x.a[3]===k).length),gap_body_disagree:te.filter(x=>(x.a[0]-1)*(x.a[1]-1)<0).length,gap_dominant:te.filter(x=>x.a[2]===2).length,gap_lag_differ:te.filter(x=>x.a[0]!==x.b[0]).length,classes:[0,1].map(k=>y.filter(v=>v===k).length),results})}return {fixtures,windows:out}}
if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(run(require("fs").readFileSync(process.argv[2],"utf8")),null,2));
