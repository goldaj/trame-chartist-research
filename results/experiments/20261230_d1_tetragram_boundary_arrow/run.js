function run(raw){
const A=(x,m)=>{if(!x)throw Error(m)};let h=0xcbf29ce484222325n;for(let i=0;i<raw.length;i++)h=((h^BigInt(raw.charCodeAt(i)))*0x100000001b3n)&0xffffffffffffffffn;A(h.toString(16)==="8bc16902c74ab2e0","hash");
const names=["LAST","COUNT8","A4","B4","ARROW4","BOUND3","JOINT","ROT","REV","LAG7"],sizes=[2,18,6,6,6,6,18,6,6,6];
const rows=raw.trimEnd().split("\n").slice(1).map(l=>{let a=l.split(",");return {d:Date.parse(a[0].replace(" ","T")),c:Math.round(Number(a[4])*100)}});
A(rows.length===3653&&rows[0].d===Date.UTC(2012,0,1)&&rows.at(-1).d===Date.UTC(2021,11,31),"dates");A(rows.every((r,i)=>Number.isSafeInteger(r.c)&&r.c>0&&(!i||r.d-rows[i-1].d===86400000)),"grid");
const sum=x=>x.reduce((a,b)=>a+b,0),eq=(a,b)=>JSON.stringify(a)===JSON.stringify(b);function bucket(a,b){A(Number.isSafeInteger(3*a)&&Number.isSafeInteger(2*b)&&a>=0&&a<=b,"safe ratio");return b===0?3:3*a<b?0:3*a>2*b?2:1}
function sg3(a){return 1+Math.sign(a)}
function compare(a,b){return a<b?0:a>b?2:1}
function shape(v){
 const a=Array(8).fill(0),b=Array(16).fill(0);
 for(let i=2;i<v.length;i++)a[(v[i-2]<<2)|(v[i-1]<<1)|v[i]]++;
 for(let i=3;i<v.length;i++)b[(v[i-3]<<3)|(v[i-2]<<2)|(v[i-1]<<1)|v[i]]++;
 const a3=a[1]-a[4],b3=a[6]-a[3],a4=b[2]-b[4],b4=b[13]-b[11];
 A(a3===+(v[0]===0&&v[1]===0)- +(v.at(-2)===0&&v.at(-1)===0),"00 boundary");
 A(b3===+(v[0]===1&&v[1]===1)- +(v.at(-2)===1&&v.at(-1)===1),"11 boundary");
 return [a3,b3,a4,b4];
}
let fixtures=0,isolated=0;for(let i=0;i<4096;i++){
 let v=Array.from({length:12},(_,k)=>(i>>k)&1),a=shape(v),b=shape(v.slice().reverse()),c=shape(v.map(x=>1-x));
 A(eq(b,a.map(x=>-x))&&eq(c,[a[1],a[0],a[3],a[2]]),"reversal complement");
 const s=v.join(""),cnt=m=>Array.from({length:s.length-m.length+1},(_,k)=>s.slice(k,k+m.length)===m).filter(Boolean).length;
 A(a[2]===cnt("0010")-cnt("0100")&&a[3]===cnt("1101")-cnt("1011"),"independent substring counts");
 isolated+=+(a[0]===0&&a[1]===0&&a[2]!==a[3]);fixtures++;
}
const ex1="000000101100".split("").map(Number),ex2="000000110100".split("").map(Number);
A(shape(ex1)[2]===1&&shape(ex2)[2]===-1,"historical counterexample");
const ret=(rs,i)=>+(rs[i].c>rs[i-1].c);
function feat(rs,i){let v=Array.from({length:8},(_,j)=>ret(rs,i-7+j)),s=v[7],n=sum(v),a=shape(v),b=shape(v.slice(1).concat(v[0])),c=shape(v.slice().reverse()),d=shape(Array.from({length:8},(_,j)=>ret(rs,i-14+j))),S=x=>sg3(x[2]-x[3]);return [s,9*s+n,3*s+sg3(a[2]),3*s+sg3(a[3]),3*s+S(a),3*s+sg3(a[0]-a[1]),9*s+3*sg3(a[2])+sg3(a[3]),3*s+S(b),3*s+S(c),3*s+S(d)]}
let cases=[],prefix=0;for(let i=32;i<rows.length-1;i++){let v=feat(rows,i);A(v.every((x,j)=>Number.isInteger(x)&&x>=0&&x<sizes[j]),"code");if(i%31===0){A(eq(feat(rows.slice(0,i+1),i),v),"prefix");prefix++}cases.push({d:rows[i+1].d,y:+(rows[i+1].c>rows[i].c),v})}
function rng(seed){return()=>{seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return(seed>>>0)/4294967296}}
function fit(tr,j){let n=[0,0],c=Array.from({length:2},()=>Array(sizes[j]).fill(0));for(let z of tr){n[z.y]++;c[z.y][z.v[j]]++}A(c.every((a,y)=>sum(a)===n[y]),"mass");return {c,v:c[0].map((x,k)=>+((c[1][k]+4/sizes[j])/(n[1]+4)>(x+4/sizes[j])/(n[0]+4)))}}
let windows=[];for(let lo=2015;lo<=2020;lo++){const hi=lo===2020?2022:lo+1,bound=Date.UTC(lo-1,0,1),start=Date.UTC(lo,0,1),end=Date.UTC(hi,0,1),tr=cases.filter(x=>x.d<bound),cal=cases.filter(x=>x.d>=bound&&x.d<start),te=cases.filter(x=>x.d>=start&&x.d<end);A(tr.at(-1).d<cal[0].d&&cal.at(-1).d<te[0].d,"split");let fitters=names.map((_,j)=>fit(tr,j)),cf=names.map((_,j)=>fit(cal,j)),y=te.map(z=>z.y),n=y.length,cls=[y.filter(x=>x===0).length,y.filter(x=>x===1).length],rd=rng(20261229+lo),ix=y.map((_,i)=>i),boots=Array.from({length:1000},()=>{let ii=[];while(ii.length<n){let k=Math.floor(rd()*n);for(let j=0;j<30&&ii.length<n;j++)ii.push((k+j)%n)}let ns=[0,0],a=new Float64Array(n);for(let i of ii){a[i]++;ns[y[i]]++}A(ns.every(x=>x>0),"nonexistent class");for(let i=0;i<n;i++)a[i]/=2*ns[y[i]];return a});
let ba=d=>d.reduce((a,x,i)=>a+x/(2*cls[y[i]]),0),score=d=>ba(d.map((v,i)=>+(v===y[i])));
function cmp(a,b){let dd=a.map((v,i)=>+(v===y[i])- +(b[i]===y[i])),pos=ix.filter(i=>dd[i]===1),neg=ix.filter(i=>dd[i]===-1);let bt=boots.map(w=>{let s=0;for(let i of pos)s+=w[i];for(let i of neg)s-=w[i];return s}).sort((a,b)=>a-b);return{delta:ba(dd),lower:bt[50],repairs:pos.length,harms:neg.length,flips:pos.length+neg.length,byClass:[0,1].map(k=>({R:pos.filter(i=>y[i]===k).length,D:neg.filter(i=>y[i]===k).length}))}}
function support(j,k,c){return c.c[0][k]>=5&&c.c[1][k]>=5}
let ta=names.map((_,j)=>te.map(z=>j<2||support(j,z.v[j],fitters[j])?fitters[j].v[z.v[j]]:fitters[0].v[z.v[0]]));
A(eq(ta[4],ta[8]),"arrow reversal relabel equivalent");let results=names.map((name,j)=>{if(j<2)return{name,ba:score(ta[j])};let cells=new Map();for(let i=0;i<n;i++){let k=te[i].v[j],a=cells.get(k)||[0,0,0];a[y[i]]++;a[2]+=+(ta[0][i]===y[i])/(2*cls[y[i]]);cells.set(k,a)}let oracle=0,restricted=0,covered=0,coveredDual=0;for(let [k,c] of cells){let best=Math.max(c[0]/(2*cls[0]),c[1]/(2*cls[1]));oracle+=best;let ok=support(j,k,fitters[j]),dual=ok&&support(j,k,cf[j]);covered+=ok?c[0]+c[1]:0;coveredDual+=dual?c[0]+c[1]:0;restricted+=dual?best:c[2]}A(restricted<=oracle+1e-12&&oracle<=1+1e-12,"ceiling");return{name,ba:score(ta[j]),absoluteLower:boots.map(w=>ta[j].reduce((a,v,i)=>a+w[i]*+(v===y[i]),0)).sort((a,b)=>a-b)[50],vsLAST:cmp(ta[j],ta[0]),vsCOUNT:cmp(ta[j],ta[1]),vsA4:cmp(ta[j],ta[2]),vsB4:cmp(ta[j],ta[3]),vsARROW:cmp(ta[j],ta[4]),vsBOUND:cmp(ta[j],ta[5]),vsROT:cmp(ta[j],ta[7]),vsREV:cmp(ta[j],ta[8]),vsLAG:cmp(ta[j],ta[9]),covered,coveredDual,cells:cells.size,oracle,restricted,unseen:te.filter(z=>fitters[j].c[0][z.v[j]]+fitters[j].c[1][z.v[j]]===0).length,codeDiffBOUND:te.filter(z=>z.v[j]!==z.v[5]).length}});
windows.push({lo,hi,n,train:tr.length,cal:cal.length,cls,results})}return{fixtures,isolated,prefix,windows}}
if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(run(require("fs").readFileSync(process.argv[2],"utf8")),null,2));