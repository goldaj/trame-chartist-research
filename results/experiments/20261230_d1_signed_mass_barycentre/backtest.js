function run(raw){
const A=(x,m)=>{if(!x)throw Error(m)};let h=0xcbf29ce484222325n;for(let i=0;i<raw.length;i++)h=((h^BigInt(raw.charCodeAt(i)))*0x100000001b3n)&0xffffffffffffffffn;A(h.toString(16)==="8bc16902c74ab2e0","hash");
const names=["LAST","COUNT8","MASS","ENERGY","COUNT-CENTRE","BAG","CENTRE-JOINT","MASS-SEPARATION","MASS-ROT","MASS-REV","MASS-LAG7"],sizes=[2,18,8,8,8,8,32,8,8,8,8];
const rows=raw.trimEnd().split("\n").slice(1).map(l=>{let a=l.split(",");return {d:Date.parse(a[0].replace(" ","T")),c:Math.round(Number(a[4])*100)}});
A(rows.length===3653&&rows[0].d===Date.UTC(2012,0,1)&&rows.at(-1).d===Date.UTC(2021,11,31),"dates");A(rows.every((r,i)=>Number.isSafeInteger(r.c)&&r.c>0&&(!i||r.d-rows[i-1].d===86400000)),"grid");
const sum=x=>x.reduce((a,b)=>a+b,0),eq=(a,b)=>JSON.stringify(a)===JSON.stringify(b);function bucket(a,b){A(Number.isSafeInteger(3*a)&&Number.isSafeInteger(2*b)&&a>=0&&a<=b,"safe ratio");return b===0?3:3*a<b?0:3*a>2*b?2:1}
function sg3(a){return 1+Math.sign(a)}
function compare(a,b){return a<b?0:a>b?2:1}
function centre(v,p,origin=0){
let a=0n,b=0n,u=0n,d=0n;
for(let i=0;i<v.length;i++){let x=BigInt(v[i]),w=x===0n?0n:p===0?1n:p===1?(x>0n?x:-x):x*x,ix=BigInt(i+origin);if(x>0n){a+=w;u+=ix*w}else if(x<0n){b+=w;d+=ix*w}}
if(!a||!b)return {ord:3,sep:3};
let diff=u*b-d*a,den=a*b;return {ord:compare(diff,0n),sep:compare(diff<0n?-diff:diff,den)}
}
let fixtures=0;for(let i=0;i<6561;i++){let z=i,v=Array.from({length:8},()=>{let x=z%3-1;z=Math.floor(z/3);return x});
for(let p of [0,1,2]){let a=centre(v,p),b=centre(v.slice().reverse(),p),c=centre(v.map(x=>-x),p),d=centre(v.map(x=>5*x),p),e=centre(v,p,43);
A(a.ord===3?(b.ord===3&&c.ord===3):(b.ord===2-a.ord&&c.ord===2-a.ord),"reverse and inversion");A(a.sep===b.sep&&a.sep===c.sep&&eq(a,d)&&eq(a,e),"invariance");
let pos=v.map((x,j)=>[x,j]).filter(x=>x[0]>0),neg=v.map((x,j)=>[x,j]).filter(x=>x[0]<0);
A((a.ord===3)===(!pos.length||!neg.length),"absence");
if(pos.length&&neg.length){let wt=x=>Math.abs(x)**p, P=sum(pos.map(x=>wt(x[0]))),N=sum(neg.map(x=>wt(x[0]))),T=sum(pos.map(x=>x[1]*wt(x[0])))*N-sum(neg.map(x=>x[1]*wt(x[0])))*P;A(a.ord===sg3(T)&&a.sep===sg3(Math.abs(T)-P*N),"independent small exact")}
}fixtures++}
const ret=(rs,i)=>{let diff=rs[i].c-rs[i-1].c,q=Math.round(Math.abs(diff)*1e6/rs[i-1].c);return Math.sign(diff)*Math.max(diff===0?0:1,q)};
function feat(rs,i){let v=Array.from({length:8},(_,j)=>ret(rs,i-7+j)),s=+(rs[i].c>rs[i-1].c),n=v.filter(x=>x>0).length,a=centre(v,1),b=centre(v,2),c=centre(v,0),d=centre(v.slice(1).concat(v[0]),1),rev=centre(v.slice().reverse(),1),lag=centre(Array.from({length:8},(_,j)=>ret(rs,i-14+j)),1),bag=bucket(sum(v.map(x=>Math.max(x,0))),sum(v.map(Math.abs)));return [s,9*s+n,4*s+a.ord,4*s+b.ord,4*s+c.ord,4*s+bag,16*s+4*a.ord+bag,4*s+a.sep,4*s+d.ord,4*s+rev.ord,4*s+lag.ord]}
let cases=[],prefix=0;for(let i=32;i<rows.length-1;i++){let v=feat(rows,i);A(v.every((x,j)=>Number.isInteger(x)&&x>=0&&x<sizes[j]),"code");if(i%31===0){A(eq(feat(rows.slice(0,i+1),i),v),"prefix");prefix++}cases.push({d:rows[i+1].d,y:+(rows[i+1].c>rows[i].c),v})}
function rng(seed){return()=>{seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return(seed>>>0)/4294967296}}
function fit(tr,j){let n=[0,0],c=Array.from({length:2},()=>Array(sizes[j]).fill(0));for(let z of tr){n[z.y]++;c[z.y][z.v[j]]++}A(c.every((a,y)=>sum(a)===n[y]),"mass");return {c,v:c[0].map((x,k)=>+((c[1][k]+4/sizes[j])/(n[1]+4)>(x+4/sizes[j])/(n[0]+4)))}}
let windows=[];for(let lo=2015;lo<=2020;lo++){const hi=lo===2020?2022:lo+1,bound=Date.UTC(lo-1,0,1),start=Date.UTC(lo,0,1),end=Date.UTC(hi,0,1),tr=cases.filter(x=>x.d<bound),cal=cases.filter(x=>x.d>=bound&&x.d<start),te=cases.filter(x=>x.d>=start&&x.d<end);A(tr.at(-1).d<cal[0].d&&cal.at(-1).d<te[0].d,"split");let fitters=names.map((_,j)=>fit(tr,j)),cf=names.map((_,j)=>fit(cal,j)),y=te.map(z=>z.y),n=y.length,cls=[y.filter(x=>x===0).length,y.filter(x=>x===1).length],rd=rng(20261229+lo),ix=y.map((_,i)=>i),boots=Array.from({length:1000},()=>{let ii=[];while(ii.length<n){let k=Math.floor(rd()*n);for(let j=0;j<30&&ii.length<n;j++)ii.push((k+j)%n)}let ns=[0,0],a=new Float64Array(n);for(let i of ii){a[i]++;ns[y[i]]++}A(ns.every(x=>x>0),"nonexistent class");for(let i=0;i<n;i++)a[i]/=2*ns[y[i]];return a});
let ba=d=>d.reduce((a,x,i)=>a+x/(2*cls[y[i]]),0),score=d=>ba(d.map((v,i)=>+(v===y[i])));
function cmp(a,b){let dd=a.map((v,i)=>+(v===y[i])- +(b[i]===y[i])),pos=ix.filter(i=>dd[i]===1),neg=ix.filter(i=>dd[i]===-1);let bt=boots.map(w=>{let s=0;for(let i of pos)s+=w[i];for(let i of neg)s-=w[i];return s}).sort((a,b)=>a-b);return{delta:ba(dd),lower:bt[50],repairs:pos.length,harms:neg.length,flips:pos.length+neg.length,byClass:[0,1].map(k=>({R:pos.filter(i=>y[i]===k).length,D:neg.filter(i=>y[i]===k).length}))}}
function support(j,k,c){return c.c[0][k]>=5&&c.c[1][k]>=5}
let ta=names.map((_,j)=>te.map(z=>j<2||support(j,z.v[j],fitters[j])?fitters[j].v[z.v[j]]:fitters[0].v[z.v[0]]));
let results=names.map((name,j)=>{if(j<2)return{name,ba:score(ta[j])};let cells=new Map();for(let i=0;i<n;i++){let k=te[i].v[j],a=cells.get(k)||[0,0,0];a[y[i]]++;a[2]+=+(ta[0][i]===y[i])/(2*cls[y[i]]);cells.set(k,a)}let oracle=0,restricted=0,covered=0,coveredDual=0;for(let [k,c] of cells){let best=Math.max(c[0]/(2*cls[0]),c[1]/(2*cls[1]));oracle+=best;let ok=support(j,k,fitters[j]),dual=ok&&support(j,k,cf[j]);covered+=ok?c[0]+c[1]:0;coveredDual+=dual?c[0]+c[1]:0;restricted+=dual?best:c[2]}A(restricted<=oracle+1e-12&&oracle<=1+1e-12,"ceiling");return{name,ba:score(ta[j]),absoluteLower:boots.map(w=>ta[j].reduce((a,v,i)=>a+w[i]*+(v===y[i]),0)).sort((a,b)=>a-b)[50],vsLAST:cmp(ta[j],ta[0]),vsCOUNT:cmp(ta[j],ta[1]),vsMASS:cmp(ta[j],ta[2]),vsENERGY:cmp(ta[j],ta[3]),vsCENTRECOUNT:cmp(ta[j],ta[4]),vsBAG:cmp(ta[j],ta[5]),vsROT:cmp(ta[j],ta[8]),vsREV:cmp(ta[j],ta[9]),vsLAG:cmp(ta[j],ta[10]),covered,coveredDual,cells:cells.size,oracle,restricted,unseen:te.filter(z=>fitters[j].c[0][z.v[j]]+fitters[j].c[1][z.v[j]]===0).length,codeDiffMASS:te.filter(z=>z.v[j]!==z.v[2]).length}});
windows.push({lo,hi,n,train:tr.length,cal:cal.length,cls,results})}return{fixtures,prefix,windows}}
if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(run(require("fs").readFileSync(process.argv[2],"utf8")),null,2));
