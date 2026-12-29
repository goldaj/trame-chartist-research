function run(raw){
const A=(x,m)=>{if(!x)throw Error(m)};let h=0xcbf29ce484222325n;for(let i=0;i<raw.length;i++)h=((h^BigInt(raw.charCodeAt(i)))*0x100000001b3n)&0xffffffffffffffffn;A(h.toString(16)==="8bc16902c74ab2e0","hash");
function cents(s){A(/^\d+(?:\.\d{1,2})?$/.test(s),"decimal");let [a,b=""]=s.split(".");return 100*Number(a)+Number((b+"00").slice(0,2))}
const rows=raw.trimEnd().split("\n").slice(1).map(l=>{let a=l.split(",");return {d:Date.parse(a[0].replace(" ","T")),o:cents(a[1]),h:cents(a[2]),l:cents(a[3]),c:cents(a[4]),v:Math.round(Number(a[5])*1e8)}});A(rows.length===3653&&rows[0].d===Date.UTC(2012,0,1)&&rows.at(-1).d===Date.UTC(2021,11,31),"dates");A(rows.every((r,i)=>Number.isSafeInteger(r.v)&&r.v>=0&&r.l>0&&r.l<=Math.min(r.o,r.c)&&Math.max(r.o,r.c)<=r.h&&(!i||r.d-rows[i-1].d===86400000)),"grid");

const sum=a=>a.reduce((x,y)=>x+y,0);function rng(seed){return()=>{seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return(seed>>>0)/4294967296}}




















const NAMES=["LAST","COUNT8","PRICE-CHANGES","RANGE-CHANGES","MARGINS","COCHANGE","SIGNED","JOINT","ROT-JOINT","REV-JOINT","OLDER-JOINT","PAIR-COUNT"];
const sizes=[2,18,16,16,128,16,30,240,240,240,240,32];
const diff=a=>a.slice(1).map((v,i)=>v-a[i]);
function interaction(a,b){let p=diff(a),q=diff(b),co=0,dot=0;for(let i=0;i<7;i++){co+=+(p[i]!==0&&q[i]!==0);dot+=p[i]*q[i]}return[co,dot]}
function feature(a,b,older){let l=a.at(-1),p=diff(a),q=diff(b),pc=p.filter(x=>x!==0).length,qc=q.filter(x=>x!==0).length,[co,dot]=interaction(a,b);
let joint=(x,y)=>{let [c,d]=interaction(x,y);return 120*l+15*c+d+7};
return [l,9*l+sum(a),8*l+pc,8*l+qc,64*l+8*pc+qc,8*l+co,15*l+dot+7,joint(a,b),joint(a,b.slice(1).concat(b[0])),joint(a,b.slice().reverse()),joint(a,older),16*l+2*co+(dot>0?1:0)]}
let support=sizes.map(()=>new Set),fixtures=0;
for(let i=0;i<65536;i++){let a=Array.from({length:8},(_,j)=>(i>>j)&1),b=Array.from({length:8},(_,j)=>(i>>(j+8))&1),[c,d]=interaction(a,b),[c2,d2]=interaction(a.slice().reverse(),b.slice().reverse());
A(c===c2&&d===d2&&Math.abs(d)<=c&&(c-d)%2===0,"identity");A(interaction(b,a).join()===interaction(a,b).join(),"exchange");A(interaction(a,b.map(v=>1-v)).join()===[c,-d].join(),"antipode");
let f=feature(a,b,b);A(f.every((x,j)=>x>=0&&x<sizes[j]),"range");f.forEach((v,j)=>support[j].add(v));fixtures++}
A(support[7].size===support[8].size&&support[7].size===support[9].size,"matched cardinality");
function range(rs,i){let cur=rs[i],prev=rs[i-1],prev2=rs[i-2];let a=(cur.h-cur.l)*prev2.c,b=(prev.h-prev.l)*prev.c;A(Number.isSafeInteger(a)&&Number.isSafeInteger(b),"range products");return +(a>b)}
let cases=[],prefix=0;
function f(i,rs){let p=Array.from({length:8},(_,j)=>+(rs[i-7+j].c>rs[i-8+j].c)),q=Array.from({length:8},(_,j)=>range(rs,i-7+j)),old=Array.from({length:8},(_,j)=>range(rs,i-15+j));return feature(p,q,old)}
for(let i=32;i<rows.length-1;i++){let v=f(i,rows);if(i%31===0){A(JSON.stringify(v)===JSON.stringify(f(i,rows.slice(0,i+1))),"prefix");prefix++}cases.push({d:rows[i+1].d,y:+(rows[i+1].c>rows[i].c),v})}
function fit(tr,j){let n=[0,0],c=Array.from({length:2},()=>Array(sizes[j]).fill(0));for(let z of tr){n[z.y]++;c[z.y][z.v[j]]++}A(c.every((a,y)=>sum(a)===n[y]),"mass");return c[0].map((x,k)=>+((c[1][k]+4/sizes[j])/(n[1]+4)>(x+4/sizes[j])/(n[0]+4)))}
let windows=[];for(let lo=2015;lo<=2020;lo++){const hi=lo===2020?2022:lo+1,bound=Date.UTC(lo-1,0,1),start=Date.UTC(lo,0,1),end=Date.UTC(hi,0,1),tr=cases.filter(x=>x.d<bound),cal=cases.filter(x=>x.d>=bound&&x.d<start),te=cases.filter(x=>x.d>=start&&x.d<end);A(tr.at(-1).d<cal[0].d&&cal.at(-1).d<te[0].d,"split");let tables=NAMES.map((_,j)=>fit(tr,j)),all=tables.map((t,j)=>te.map(z=>t[z.v[j]])),y=te.map(z=>z.y),ix=y.map((_,i)=>i),rd=rng(20261229+lo),n=y.length,cls=[y.filter(x=>x===0).length,y.filter(x=>x===1).length];
 let boots=Array.from({length:1000},()=>{let ii=[];while(ii.length<n){let k=Math.floor(rd()*n);for(let j=0;j<30&&ii.length<n;j++)ii.push((k+j)%n)}let ns=[0,0],a=new Float64Array(n);for(let i of ii){a[i]++;ns[y[i]]++}A(ns.every(x=>x>0),"nonexistent class");for(let i=0;i<n;i++)a[i]/=2*ns[y[i]];return a});
 const ba=v=>v.reduce((a,x,i)=>a+x/(2*cls[y[i]]),0);
 let results=all.map((d,j)=>{let ok=d.map((v,i)=>+(v===y[i]));function compare(b){let dd=ok.map((v,i)=>v-+(all[b][i]===y[i])),pos=ix.filter(i=>dd[i]===1),neg=ix.filter(i=>dd[i]===-1);let bt=boots.map(w=>{let s=0;for(let i of pos)s+=w[i];for(let i of neg)s-=w[i];return s}).sort((a,b)=>a-b);return{delta:ba(dd),lower:bt[50],repairs:pos.length,harms:neg.length,flips:pos.length+neg.length}}return{name:NAMES[j],ba:ba(ok),vsLAST:compare(0),vsCOUNT:compare(1),vsMARGINS:compare(4),vsCOCHANGE:compare(5),vsROT:compare(8),vsREV:compare(9),vsOLDER:compare(10)}});let diag={trainDistinct:NAMES.map((_,j)=>new Set(tr.map(z=>z.v[j])).size),testDistinct:NAMES.map((_,j)=>new Set(te.map(z=>z.v[j])).size),testUnseen:NAMES.map((_,j)=>{let s=new Set(tr.map(z=>z.v[j]));return te.filter(z=>!s.has(z.v[j])).length}),rotChanged:te.filter(z=>z.v[7]!==z.v[8]).length,revChanged:te.filter(z=>z.v[7]!==z.v[9]).length,olderChanged:te.filter(z=>z.v[7]!==z.v[10]).length};
 windows.push({lo,hi,n:te.length,train:tr.length,diag,results});}return{fixtures,legal:support.map(s=>s.size),prefix,windows}}
if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(run(require("fs").readFileSync(process.argv[2],"utf8")),null,2));
