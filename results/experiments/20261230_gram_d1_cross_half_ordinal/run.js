function run(raw){
const A=(x,m)=>{if(!x)throw Error(m)},eq=(x,y)=>JSON.stringify(x)===JSON.stringify(y);
let hash=0xcbf29ce484222325n;for(let i=0;i<raw.length;i++)hash=((hash^BigInt(raw.charCodeAt(i)))*0x100000001b3n)&0xffffffffffffffffn;A(hash.toString(16)==="8bc16902c74ab2e0","hash");
const rows=raw.trimEnd().split("\n").slice(1).map(l=>{let a=l.split(",");return {d:Date.parse(a[0].replace(" ","T")),c:Math.round(Number(a[4])*100)}});
A(rows.length===3653&&rows[0].d===Date.UTC(2012,0,1)&&rows.at(-1).d===Date.UTC(2021,11,31),"dates");A(rows.every((r,i)=>Number.isSafeInteger(r.c)&&r.c>0&&(!i||r.d-rows[i-1].d===86400000)),"grid");
const sum=x=>x.reduce((a,b)=>a+b,0),ret=(rs,i)=>{let diff=rs[i].c-rs[i-1].c,q=Math.round(Math.abs(diff)*1e6/rs[i-1].c);return Math.sign(diff)*Math.max(diff===0?0:1,q)};
const names=["LAST","COUNT8","CROSS-SIGNED","CROSS-ABS","CROSS-SIGN","CROSS-REV","CROSS-ROT","CROSS-LAG7","CROSS-INTERLEAVED","PAIRED","HALF-NET","RANK-LAST"],sizes=[2,18,10,10,10,10,10,10,10,10,10,8];
function cross(v){let d=0;for(let i=0;i<4;i++)for(let j=4;j<8;j++)d+=Math.sign(v[j]-v[i]);return d}
const bin=d=>d<=-5?0:d<0?1:d===0?2:d<=4?3:4;
function code(v,mode){if(mode==="ABS")v=v.map(Math.abs);if(mode==="SIGN")v=v.map(Math.sign);return bin(cross(v))}
let fixtures=0,distinct=0,reverseDifferent=0,interleavedDifferent=0;
for(let i=0;i<6561;i++){let z=i,v=Array.from({length:8},()=>{let x=z%3-1;z=Math.floor(z/3);return x}),a=cross(v),rev=v.slice().reverse(),inter=[v[0],v[2],v[4],v[6],v[1],v[3],v[5],v[7]];
A(a===-cross(rev)&&bin(a)+bin(-a)===4,"reverse");A(a===cross(v.map(x=>7*x+4)),"positive affine");
A(a===cross(v.slice(0,4).reverse().concat(v.slice(4).reverse())),"within group permutation");
A(Math.abs(a)<=16,"range");distinct+=+(code(v,"SIGNED")!==code(v,"ABS"));reverseDifferent+=+(code(v,"SIGNED")!==code(rev,"SIGNED"));interleavedDifferent+=+(code(v,"SIGNED")!==code(inter,"SIGNED"));fixtures++}
function feat(rs,i){let v=Array.from({length:8},(_,j)=>ret(rs,i-7+j)),s=+(rs[i].c>rs[i-1].c),n=v.filter(x=>x>0).length,
lag=Array.from({length:8},(_,j)=>ret(rs,i-14+j)),rev=v.slice().reverse(),rot=v.slice(1).concat(v[0]),inter=[v[0],v[2],v[4],v[6],v[1],v[3],v[5],v[7]];
let a=v.filter(x=>x<v.at(-1)).length,paired=4*sum(v.slice(4).map((w,j)=>Math.sign(w-v[j]))),net=sum(v.slice(4))-sum(v.slice(0,4));
return [s,9*s+n,5*s+code(v,"SIGNED"),5*s+code(v,"ABS"),5*s+code(v,"SIGN"),5*s+code(rev,"SIGNED"),5*s+code(rot,"SIGNED"),5*s+code(lag,"SIGNED"),5*s+code(inter,"SIGNED"),5*s+bin(paired),5*s+bin(16*Math.sign(net)),4*s+Math.min(3,Math.floor(a/2))]}
let cases=[],prefix=0;for(let i=32;i<rows.length-1;i++){let v=feat(rows,i);A(v.every((x,j)=>Number.isInteger(x)&&x>=0&&x<sizes[j]),"code");if(i%31===0){A(eq(feat(rows.slice(0,i+1),i),v),"prefix");prefix++}cases.push({d:rows[i+1].d,y:+(rows[i+1].c>rows[i].c),v})}
function rng(seed){return()=>{seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return(seed>>>0)/4294967296}}
function fit(tr,j){let n=[0,0],c=Array.from({length:2},()=>Array(sizes[j]).fill(0));for(let z of tr){n[z.y]++;c[z.y][z.v[j]]++}A(c.every((a,y)=>sum(a)===n[y]),"mass");return {c,v:c[0].map((x,k)=>+((c[1][k]+4/sizes[j])/(n[1]+4)>(x+4/sizes[j])/(n[0]+4)))}}
const supported=(f,k)=>Math.min(f.c[0][k],f.c[1][k])>=5;
let windows=[];for(let lo=2015;lo<=2020;lo++){const hi=lo===2020?2022:lo+1,bound=Date.UTC(lo-1,0,1),start=Date.UTC(lo,0,1),end=Date.UTC(hi,0,1),tr=cases.filter(x=>x.d<bound),cal=cases.filter(x=>x.d>=bound&&x.d<start),te=cases.filter(x=>x.d>=start&&x.d<end);A(tr.at(-1).d<cal[0].d&&cal.at(-1).d<te[0].d,"split");let fitters=names.map((_,j)=>fit(tr,j)),cf=names.map((_,j)=>fit(cal,j)),y=te.map(z=>z.y),n=y.length,cls=[y.filter(x=>x===0).length,y.filter(x=>x===1).length],rd=rng(20261229+lo),ix=y.map((_,i)=>i),boots=Array.from({length:1000},()=>{let ii=[];while(ii.length<n){let k=Math.floor(rd()*n);for(let j=0;j<30&&ii.length<n;j++)ii.push((k+j)%n)}let ns=[0,0],a=new Float64Array(n);for(let i of ii){a[i]++;ns[y[i]]++}A(ns.every(x=>x>0),"nonexistent class");for(let i=0;i<n;i++)a[i]/=2*ns[y[i]];return a});
let ba=d=>d.reduce((a,x,i)=>a+x/(2*cls[y[i]]),0),score=d=>ba(d.map((v,i)=>+(v===y[i])));
function lower(dd){return boots.map(w=>dd.reduce((s,v,i)=>s+w[i]*v,0)).sort((a,b)=>a-b)[50]}
function cmp(a,b){let dd=a.map((v,i)=>+(v===y[i])- +(b[i]===y[i])),pos=ix.filter(i=>dd[i]===1),neg=ix.filter(i=>dd[i]===-1);return{delta:ba(dd),lower:lower(dd),repairs:pos.length,harms:neg.length,flips:pos.length+neg.length,byClass:[0,1].map(k=>({R:pos.filter(i=>y[i]===k).length,D:neg.filter(i=>y[i]===k).length}))}}
let pred=names.map((_,j)=>te.map(z=>j<2||supported(fitters[j],z.v[j])?fitters[j].v[z.v[j]]:fitters[0].v[z.v[0]]));
let result=names.map((name,j)=>{if(j<2)return{name,ba:score(pred[j])};let cells=new Map();for(let i=0;i<n;i++){let k=te[i].v[j],a=cells.get(k)||[0,0,0];a[y[i]]++;a[2]+=+(pred[0][i]===y[i])/(2*cls[y[i]]);cells.set(k,a)}let oracle=0,dual=0,cover=0,coverDual=0;for(let [k,c] of cells){let best=Math.max(c[0]/(2*cls[0]),c[1]/(2*cls[1]));oracle+=best;let ok=supported(fitters[j],k),d=ok&&supported(cf[j],k);cover+=ok?c[0]+c[1]:0;coverDual+=d?c[0]+c[1]:0;dual+=d?best:c[2]}A(dual<=oracle+1e-12,"ceiling");return{name,ba:score(pred[j]),absoluteLower:lower(pred[j].map((v,i)=>+(v===y[i]))),vsLAST:cmp(pred[j],pred[0]),vsCOUNT:cmp(pred[j],pred[1]),vsSIGNED:cmp(pred[j],pred[2]),vsABS:cmp(pred[j],pred[3]),vsSIGN:cmp(pred[j],pred[4]),vsREV:cmp(pred[j],pred[5]),vsROT:cmp(pred[j],pred[6]),vsLAG:cmp(pred[j],pred[7]),vsRANK:cmp(pred[j],pred[11]),cover,coverDual,oracle,dual,differentCodeFromSigned:te.filter(z=>z.v[j]!==z.v[2]).length,vsRankDiff:te.filter(z=>z.v[j]!==z.v[11]).length,unseen:te.filter(z=>sum(fitters[j].c.map(a=>a[z.v[j]]))===0).length}});windows.push({lo,hi,n,train:tr.length,cal:cal.length,cls,result})}
return{fixtures,distinct,reverseDifferent,interleavedDifferent,prefix,windows}}
if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(run(require("fs").readFileSync(process.argv[2],"utf8")),null,2));
