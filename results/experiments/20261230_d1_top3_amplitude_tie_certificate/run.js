function run(raw){
const A=(x,m)=>{if(!x)throw Error(m)};let h=0xcbf29ce484222325n;for(let i=0;i<raw.length;i++)h=((h^BigInt(raw.charCodeAt(i)))*0x100000001b3n)&0xffffffffffffffffn;A(h.toString(16)==="8bc16902c74ab2e0","hash");
const names=["LAST","COUNT8","SUM-FIRST","SUM-LAST","SUM-CERT","RUN-FIRST","RUN-LAST","RUN-CERT","JOINT","LAG7"],sizes=[2,18,8,8,8,8,8,8,32,32];
const rows=raw.trimEnd().split("\n").slice(1).map(l=>{let a=l.split(",");return {d:Date.parse(a[0].replace(" ","T")),c:Math.round(Number(a[4])*100)}});
A(rows.length===3653&&rows[0].d===Date.UTC(2012,0,1)&&rows.at(-1).d===Date.UTC(2021,11,31),"dates");A(rows.every((r,i)=>Number.isSafeInteger(r.c)&&r.c>0&&(!i||r.d-rows[i-1].d===86400000)),"grid");
const sum=x=>x.reduce((a,b)=>a+b,0),eq=(a,b)=>JSON.stringify(a)===JSON.stringify(b);function bucket(a,b){A(Number.isSafeInteger(3*a)&&Number.isSafeInteger(2*b)&&a>=0&&a<=b,"safe ratio");return b===0?3:3*a<b?0:3*a>2*b?2:1}
function sg3(a){return 1+Math.sign(a)}
function compare(a,b){return a<b?0:a>b?2:1}
const masks=Array.from({length:256},(_,i)=>i).filter(m=>Array.from({length:8},(_,j)=>(m>>j)&1).reduce((a,b)=>a+b,0)===3);
function stats(v,m){
 let p=0,n=0,mp=0,mn=0,z=0;
 for(let i=0;i<8;i++){let s=(m>>i)&1?Math.sign(v[i]):0;z+=s;p=s===1?p+1:0;n=s===-1?n+1:0;mp=Math.max(mp,p);mn=Math.max(mn,n)}
 return [1+Math.sign(z),1+Math.sign(mp-mn)];
}
function shape(v){
 let a=v.map(Math.abs),sorted=a.slice().sort((x,y)=>y-x),lim=sorted[2],must=0,can=0;
 for(let i=0;i<8;i++){if(a[i]>lim)must|=1<<i;if(a[i]>=lim)can|=1<<i}
 const feasible=masks.filter(m=>(m&must)===must&&(m&can)===m);A(feasible.length>0,"feasible");
 const first=a.map((_,i)=>i).sort((i,j)=>a[j]-a[i]||i-j).slice(0,3).reduce((m,j)=>m|(1<<j),0),last=a.map((_,i)=>i).sort((i,j)=>a[j]-a[i]||j-i).slice(0,3).reduce((m,j)=>m|(1<<j),0);
 A(feasible.includes(first)&&feasible.includes(last),"witnesses");
 const f=stats(v,first),l=stats(v,last),s=feasible.map(m=>stats(v,m));
 const k=[0,1].map(j=>s.every(x=>x[j]===s[0][j])?s[0][j]:3);
 return [f[0],l[0],k[0],f[1],l[1],k[1],feasible.length];
}
let fixtures=0,ambS=0,ambR=0,hiddenS=0,hiddenR=0;for(let i=0;i<6561;i++){
 let z=i,v=Array.from({length:8},()=>{let x=z%3-1;z=Math.floor(z/3);return x});
 let a=shape(v),b=shape(v.slice().reverse()),c=shape(v.map(x=>-x));A(eq(a,shape(v.map(x=>5*x))),"scale");
 A(a[0]===b[1]&&a[1]===b[0]&&a[3]===b[4]&&a[4]===b[3]&&a[2]===b[2]&&a[5]===b[5],"reverse");
 A(eq(c.slice(0,6),a.slice(0,6).map(x=>x===3?3:2-x)),"sign");
 const av=v.map(Math.abs),max=masks.filter(m=>Math.min(...av.filter((_,k)=>(m>>k)&1))>=Math.max(...av.filter((_,k)=>!((m>>k)&1))));
 A(max.length===a[6],"independent feasibility");let all=max.map(m=>stats(v,m));A([0,1].every(j=>a[j?5:2]===(new Set(all.map(x=>x[j])).size===1?all[0][j]:3)),"certificate");
 ambS+=+(a[2]===3);ambR+=+(a[5]===3);hiddenS+=+(a[2]===3&&a[0]===a[1]);hiddenR+=+(a[5]===3&&a[3]===a[4]);fixtures++;
}
const ret=(rs,i)=>{let diff=rs[i].c-rs[i-1].c,q=Math.round(Math.abs(diff)*1e6/rs[i-1].c);return Math.sign(diff)*Math.max(diff===0?0:1,q)};
function feat(rs,i){let v=Array.from({length:8},(_,j)=>ret(rs,i-7+j)),s=+(rs[i].c>rs[i-1].c),n=v.filter(x=>x>0).length,a=shape(v),b=shape(Array.from({length:8},(_,j)=>ret(rs,i-14+j)));return [s,9*s+n,4*s+a[0],4*s+a[1],4*s+a[2],4*s+a[3],4*s+a[4],4*s+a[5],16*s+4*a[2]+a[5],16*s+4*b[2]+b[5]]}
let cases=[],prefix=0;for(let i=32;i<rows.length-1;i++){let v=feat(rows,i);A(v.every((x,j)=>Number.isInteger(x)&&x>=0&&x<sizes[j]),"code");if(i%31===0){A(eq(feat(rows.slice(0,i+1),i),v),"prefix");prefix++}cases.push({d:rows[i+1].d,y:+(rows[i+1].c>rows[i].c),v})}
function rng(seed){return()=>{seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return(seed>>>0)/4294967296}}
function fit(tr,j){let n=[0,0],c=Array.from({length:2},()=>Array(sizes[j]).fill(0));for(let z of tr){n[z.y]++;c[z.y][z.v[j]]++}A(c.every((a,y)=>sum(a)===n[y]),"mass");return {c,v:c[0].map((x,k)=>+((c[1][k]+4/sizes[j])/(n[1]+4)>(x+4/sizes[j])/(n[0]+4)))}}
let windows=[];for(let lo=2015;lo<=2020;lo++){const hi=lo===2020?2022:lo+1,bound=Date.UTC(lo-1,0,1),start=Date.UTC(lo,0,1),end=Date.UTC(hi,0,1),tr=cases.filter(x=>x.d<bound),cal=cases.filter(x=>x.d>=bound&&x.d<start),te=cases.filter(x=>x.d>=start&&x.d<end);A(tr.at(-1).d<cal[0].d&&cal.at(-1).d<te[0].d,"split");let fitters=names.map((_,j)=>fit(tr,j)),cf=names.map((_,j)=>fit(cal,j)),y=te.map(z=>z.y),n=y.length,cls=[y.filter(x=>x===0).length,y.filter(x=>x===1).length],rd=rng(20261229+lo),ix=y.map((_,i)=>i),boots=Array.from({length:1000},()=>{let ii=[];while(ii.length<n){let k=Math.floor(rd()*n);for(let j=0;j<30&&ii.length<n;j++)ii.push((k+j)%n)}let ns=[0,0],a=new Float64Array(n);for(let i of ii){a[i]++;ns[y[i]]++}A(ns.every(x=>x>0),"nonexistent class");for(let i=0;i<n;i++)a[i]/=2*ns[y[i]];return a});
let ba=d=>d.reduce((a,x,i)=>a+x/(2*cls[y[i]]),0),score=d=>ba(d.map((v,i)=>+(v===y[i])));
function cmp(a,b){let dd=a.map((v,i)=>+(v===y[i])- +(b[i]===y[i])),pos=ix.filter(i=>dd[i]===1),neg=ix.filter(i=>dd[i]===-1);let bt=boots.map(w=>{let s=0;for(let i of pos)s+=w[i];for(let i of neg)s-=w[i];return s}).sort((a,b)=>a-b);return{delta:ba(dd),lower:bt[50],repairs:pos.length,harms:neg.length,flips:pos.length+neg.length,byClass:[0,1].map(k=>({R:pos.filter(i=>y[i]===k).length,D:neg.filter(i=>y[i]===k).length}))}}
function support(j,k,c){return c.c[0][k]>=5&&c.c[1][k]>=5}
let ta=names.map((_,j)=>te.map(z=>j<2||support(j,z.v[j],fitters[j])?fitters[j].v[z.v[j]]:fitters[0].v[z.v[0]]));
let results=names.map((name,j)=>{if(j<2)return{name,ba:score(ta[j])};let cells=new Map();for(let i=0;i<n;i++){let k=te[i].v[j],a=cells.get(k)||[0,0,0];a[y[i]]++;a[2]+=+(ta[0][i]===y[i])/(2*cls[y[i]]);cells.set(k,a)}let oracle=0,restricted=0,covered=0,coveredDual=0;for(let [k,c] of cells){let best=Math.max(c[0]/(2*cls[0]),c[1]/(2*cls[1]));oracle+=best;let ok=support(j,k,fitters[j]),dual=ok&&support(j,k,cf[j]);covered+=ok?c[0]+c[1]:0;coveredDual+=dual?c[0]+c[1]:0;restricted+=dual?best:c[2]}A(restricted<=oracle+1e-12&&oracle<=1+1e-12,"ceiling");return{name,ba:score(ta[j]),absoluteLower:boots.map(w=>ta[j].reduce((a,v,i)=>a+w[i]*+(v===y[i]),0)).sort((a,b)=>a-b)[50],vsLAST:cmp(ta[j],ta[0]),vsCOUNT:cmp(ta[j],ta[1]),vsSUMFIRST:cmp(ta[j],ta[2]),vsSUMLAST:cmp(ta[j],ta[3]),vsSUMCERT:cmp(ta[j],ta[4]),vsRUNFIRST:cmp(ta[j],ta[5]),vsRUNLAST:cmp(ta[j],ta[6]),vsRUNCERT:cmp(ta[j],ta[7]),vsLAG:cmp(ta[j],ta[9]),covered,coveredDual,cells:cells.size,oracle,restricted,unseen:te.filter(z=>fitters[j].c[0][z.v[j]]+fitters[j].c[1][z.v[j]]===0).length,codeDiffSUMFIRST:te.filter(z=>z.v[j]!==z.v[2]).length,ambiguousSum:te.filter(z=>z.v[4]%4===3).length,ambiguousRun:te.filter(z=>z.v[7]%4===3).length}});
windows.push({lo,hi,n,train:tr.length,cal:cal.length,cls,results})}return{fixtures,ambS,ambR,hiddenS,hiddenR,prefix,windows}}
if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(run(require("fs").readFileSync(process.argv[2],"utf8")),null,2));