function run(raw){
const A=(x,m)=>{if(!x)throw Error(m)};let h=0xcbf29ce484222325n;for(let i=0;i<raw.length;i++)h=((h^BigInt(raw.charCodeAt(i)))*0x100000001b3n)&0xffffffffffffffffn;A(h.toString(16)==="8bc16902c74ab2e0","hash");
function cents(s){A(/^\d+(?:\.\d{1,2})?$/.test(s),"decimal");let [a,b=""]=s.split(".");return 100*Number(a)+Number((b+"00").slice(0,2))}
const rows=raw.trimEnd().split("\n").slice(1).map(l=>{let a=l.split(",");return {d:Date.parse(a[0].replace(" ","T")),o:cents(a[1]),h:cents(a[2]),l:cents(a[3]),c:cents(a[4]),v:Math.round(Number(a[5])*1e8)}});A(rows.length===3653&&rows[0].d===Date.UTC(2012,0,1)&&rows.at(-1).d===Date.UTC(2021,11,31),"dates");A(rows.every((r,i)=>Number.isSafeInteger(r.v)&&r.v>=0&&r.l>0&&r.l<=Math.min(r.o,r.c)&&Math.max(r.o,r.c)<=r.h&&(!i||r.d-rows[i-1].d===86400000)),"grid");

const sum=a=>a.reduce((x,y)=>x+y,0);function rng(seed){return()=>{seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return(seed>>>0)/4294967296}}



















const NAMES=["LAST","COUNT8","LAG1","LAG2","LAG3","LAG12","LAG123","LAG12-ROT","LAG12-REVERSE","LAG12-BAG","LOCAL23","LAG12-OLDER"];
const templates=Array.from({length:3},(_,k)=>k+1);
function dif(w,k){let n=0;for(let i=k;i<w.length;i++)n+=+(w[i]!==w[i-k]);return n}
function feature(w){
 let l=w.at(-1),cnt=sum(w.slice(-8)),[a,b,c]=templates.map(k=>dif(w,k));
 let rot=[...w.slice(1,-1),w[0],l],rev=[...w.slice(0,-1).reverse(),l];
 let prior=w.slice(0,-1),sort=w.slice(0,-1).sort((a,b)=>a-b).concat(l);
 let encode=(x,y)=>x*15+y;
 return [l,9*l+cnt,16*l+a,15*l+b,14*l+c,240*l+encode(a,b),3360*l+14*encode(a,b)+c,240*l+encode(dif(rot,1),dif(rot,2)),240*l+encode(dif(rev,1),dif(rev,2)),240*l+encode(dif(sort,1),dif(sort,2)),4*l+2*+(w.at(-1)!==w.at(-3))+(w.at(-1)!==w.at(-4)),240*l+encode(dif(prior,1),dif(prior,2))]}
const sizes=[2,18,32,30,28,480,6720,480,480,480,8,480];
let support=sizes.map(k=>new Set),fixtures=0,reverseInvariant=0,nonAlias=new Set;
for(let i=0;i<65536;i++){let w=Array.from({length:16},(_,j)=>(i>>j)&1),v=feature(w),rev=w.slice().reverse();
 A(v.every((x,j)=>x>=0&&x<sizes[j]),"range");A(templates.every(k=>dif(w,k)===dif(rev,k)),"full reversal");A(dif(w,2)<=2*dif(w,1)&&dif(w,3)<=3*dif(w,1),"triangle bound");
 A((dif(w,2)%2)===(+(w[0]!==w[14])^+(w[1]!==w[15])),"parity lag2");reverseInvariant++;
 let a=dif(w,1),b=dif(w,2),c=dif(w,3);nonAlias.add([a,b,c].join(','));v.forEach((x,j)=>support[j].add(x));fixtures++}
let cases=[],prefix=0;function f(i,rs){let w=Array.from({length:16},(_,j)=>+(rs[i-15+j].c>rs[i-16+j].c));return feature(w)}for(let i=32;i<rows.length-1;i++){let v=f(i,rows);if(i%31===0){A(JSON.stringify(v)===JSON.stringify(f(i,rows.slice(0,i+1))),"prefix");prefix++}cases.push({d:rows[i+1].d,y:+(rows[i+1].c>rows[i].c),v})}
function fit(tr,j){let n=[0,0],c=Array.from({length:2},()=>Array(sizes[j]).fill(0));for(let z of tr){n[z.y]++;c[z.y][z.v[j]]++}A(c.every((a,y)=>sum(a)===n[y]),"mass");return c[0].map((x,k)=>+((c[1][k]+4/sizes[j])/(n[1]+4)>(x+4/sizes[j])/(n[0]+4)))}
let windows=[];for(let lo=2015;lo<=2020;lo++){const hi=lo===2020?2022:lo+1,bound=Date.UTC(lo-1,0,1),start=Date.UTC(lo,0,1),end=Date.UTC(hi,0,1),tr=cases.filter(x=>x.d<bound),cal=cases.filter(x=>x.d>=bound&&x.d<start),te=cases.filter(x=>x.d>=start&&x.d<end);A(tr.at(-1).d<cal[0].d&&cal.at(-1).d<te[0].d,"split");let tables=NAMES.map((_,j)=>fit(tr,j)),all=tables.map((t,j)=>te.map(z=>t[z.v[j]])),y=te.map(z=>z.y),ix=y.map((_,i)=>i),rd=rng(20261229+lo),n=y.length,cls=[y.filter(x=>x===0).length,y.filter(x=>x===1).length];
 let boots=Array.from({length:1000},()=>{let ii=[];while(ii.length<n){let k=Math.floor(rd()*n);for(let j=0;j<30&&ii.length<n;j++)ii.push((k+j)%n)}let ns=[0,0],a=new Float64Array(n);for(let i of ii){a[i]++;ns[y[i]]++}A(ns.every(x=>x>0),"nonexistent class");for(let i=0;i<n;i++)a[i]/=2*ns[y[i]];return a});
 const ba=v=>v.reduce((a,x,i)=>a+x/(2*cls[y[i]]),0);
 let results=all.map((d,j)=>{let ok=d.map((v,i)=>+(v===y[i]));function compare(b){let dd=ok.map((v,i)=>v-+(all[b][i]===y[i])),pos=ix.filter(i=>dd[i]===1),neg=ix.filter(i=>dd[i]===-1);let bt=boots.map(w=>{let s=0;for(let i of pos)s+=w[i];for(let i of neg)s-=w[i];return s}).sort((a,b)=>a-b);return{delta:ba(dd),lower:bt[50],repairs:pos.length,harms:neg.length,flips:pos.length+neg.length}}return{name:NAMES[j],ba:ba(ok),vsLAST:compare(0),vsCOUNT:compare(1),vsLAG1:compare(2),vsLAG12:compare(5),vsROT:compare(7),vsREVERSE:compare(8)}});let diag={trainDistinct:NAMES.map((_,j)=>new Set(tr.map(z=>z.v[j])).size),testDistinct:NAMES.map((_,j)=>new Set(te.map(z=>z.v[j])).size),testUnseen:NAMES.map((_,j)=>{let s=new Set(tr.map(z=>z.v[j]));return te.filter(z=>!s.has(z.v[j])).length}),rotChanged:te.filter(z=>z.v[5]!==z.v[7]).length,revChanged:te.filter(z=>z.v[5]!==z.v[8]).length,bagChanged:te.filter(z=>z.v[5]!==z.v[9]).length};
 windows.push({lo,hi,n:te.length,train:tr.length,diag,results});}return{fixtures,reverseInvariant,triples:nonAlias.size,legal:support.map(s=>s.size),prefix,windows}}
if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(run(require("fs").readFileSync(process.argv[2],"utf8")),null,2));
