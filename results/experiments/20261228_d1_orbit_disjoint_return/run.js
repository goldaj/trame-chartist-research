function run(raw){
const A=(x,m)=>{if(!x)throw Error(m)};let h=0xcbf29ce484222325n;for(let i=0;i<raw.length;i++)h=((h^BigInt(raw.charCodeAt(i)))*0x100000001b3n)&0xffffffffffffffffn;A(h.toString(16)==="8bc16902c74ab2e0","hash");
function cents(s){A(/^\d+(?:\.\d{1,2})?$/.test(s),"decimal");let [a,b=""]=s.split(".");return 100*Number(a)+Number((b+"00").slice(0,2))}
const rows=raw.trimEnd().split("\n").slice(1).map(l=>{let a=l.split(",");return {d:Date.parse(a[0].replace(" ","T")),o:cents(a[1]),h:cents(a[2]),l:cents(a[3]),c:cents(a[4]),v:Math.round(Number(a[5])*1e8)}});A(rows.length===3653&&rows[0].d===Date.UTC(2012,0,1)&&rows.at(-1).d===Date.UTC(2021,11,31),"dates");A(rows.every((r,i)=>Number.isSafeInteger(r.v)&&r.v>=0&&r.l>0&&r.l<=Math.min(r.o,r.c)&&Math.max(r.o,r.c)<=r.h&&(!i||r.d-rows[i-1].d===86400000)),"grid");

const sum=a=>a.reduce((x,y)=>x+y,0);function rng(seed){return()=>{seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return(seed>>>0)/4294967296}}





function rev(w){return ((w&1)<<3)|((w&2)<<1)|((w&4)>>1)|((w&8)>>3)}
function orbit(w){return Math.min(w,rev(w),15^w,15^rev(w))}
function rel(a,b){return +(a===b)+2*(a===rev(b))+4*(a===(15^b))+8*(a===(15^rev(b)))}
const reps=[...new Set(Array.from({length:16},(_,i)=>orbit(i)))].sort((a,b)=>a-b);
function bucket(g){return g===0?0:g===1?1:g<=4?2:3}
function seq(bits){let w=0,last=new Map(),exact=new Map(),dis=new Map(),out=[];for(let i=0;i<bits.length;i++){w=((w<<1)|bits[i])&15;if(i<3){out.push(null);continue}if(i>=7){let z=out[i-4];dis.set(orbit(z.w),{w:z.w,i:i-4})}let o=orbit(w),dp=dis.get(o),dr=dp?rel(w,dp.w):0,dg=dp?bucket(i-dp.i):0,p=last.get(o),q=exact.get(w),base4=4*bits[i],r=p?rel(w,p.w):0,g=p?bucket(i-p.i):0,e=q===undefined?0:bucket(i-q),oi=reps.indexOf(o),prev=out.at(-1),lr=prev?prev.r:0;out.push({w,r,g,e,dr,dg,k:[bits[i],w,2*oi+bits[i],base4+g,base4+e,16*bits[i]+r,64*bits[i]+4*r+g,16*bits[i]+lr,base4+dg,16*bits[i]+dr,64*bits[i]+4*dr+dg]});last.set(o,{w,i});exact.set(w,i)}return out}
let fixtures=0,checks=0,relationMasks=new Set(),orbits=new Map(),ambiguous=0,relationDifferent=0,disjointDifferent=0;
for(let a=0;a<16;a++){let o=orbit(a);A(orbit(rev(a))===o&&orbit(a^15)===o,"orbit");orbits.set(o,(orbits.get(o)||0)+1);for(let b=0;b<16;b++){let r=rel(a,b);A((r!==0)===(orbit(a)===orbit(b)),"orbit criterion");A(r===rel(b,a),"symmetry");A(r===rel(a^15,b^15),"complement");if(r){relationMasks.add(r);if(r&(r-1))ambiguous++}}}
for(let j=0;j<2**12;j++){let bits=Array.from({length:12},(_,i)=>(j>>i)&1),a=seq(bits),b=seq(bits.map(x=>1-x));for(let i=3;i<12;i++){let p=a[i];A(JSON.stringify(p)===JSON.stringify(seq(bits.slice(0,i+1)).at(-1)),"prefix");A(p.r===b[i].r&&p.g===b[i].g&&p.e===b[i].e&&p.dr===b[i].dr&&p.dg===b[i].dg,"complement path");if(p.r!==0&&!(p.r&1))relationDifferent++;if(p.dr!==p.r)disjointDifferent++;let brute=0,bruteg=0;for(let j=i-4;j>=3;j--){if(orbit(a[j].w)===orbit(p.w)){brute=rel(p.w,a[j].w);bruteg=bucket(i-j);break}}A(brute===p.dr&&bruteg===p.dg,'disjoint reference');checks++}fixtures++}
const rr=rows.slice(1).map((z,i)=>+(z.c>rows[i].c)),seqs=seq(rr),cases=[];for(let t=19;t<rows.length-1;t++){let p=seqs[t-1];cases.push({k:p.k,y:+(rows[t+1].c>rows[t].c),d:rows[t+1].d,r:p.r,g:p.g,dr:p.dr,dg:p.dg})}
const names=["LAST","WORD","ORBIT","ORBIT-AGE","WORD-AGE","REL","REL-AGE","REL-LAG","DIS-AGE","DIS-REL","DIS-REL-AGE"],sizes=[2,16,2*reps.length,8,8,32,128,32,8,32,128];
function fit(xs,j){let f=[0,1].map(y=>{let a=Array(sizes[j]).fill(4/sizes[j]);for(let x of xs)if(x.y===y)a[x.k[j]]++;let n=sum(a);return a.map(v=>v/n)});return f[1].map((v,i)=>v/(v+f[0][i]))}

let out=[];for(let lo of [2015,2016,2017,2018,2019,2020]){let hi=lo===2020?2022:lo+1,tr=cases.filter(x=>x.d<Date.UTC(lo,0,1)),te=cases.filter(x=>x.d>=Date.UTC(lo,0,1)&&x.d<Date.UTC(hi,0,1));let probs=names.map((_,j)=>{let p=fit(tr,j);return te.map(x=>p[x.k[j]])}),y=te.map(x=>x.y),ix=y.map((_,i)=>i),dec=probs.map(p=>p.map(v=>+(v>.5)));let r=rng(20261228+lo);
function ba(v,ii){let n=[0,0],k=[0,0];for(let i of ii){n[y[i]]++;k[y[i]]+=v[i]}return(k[0]/n[0]+k[1]/n[1])/2}
let boots=Array.from({length:1000},()=>{let ii=[];while(ii.length<y.length){let k=Math.floor(r()*y.length);for(let z=0;z<30&&ii.length<y.length;z++)ii.push((k+z)%y.length)}return ii});
let results=names.map((name,j)=>{let ok=dec[j].map((v,i)=>+(v===y[i]));function cmp(b){let diff=ok.map((v,i)=>v-+(dec[b][i]===y[i])),bt=boots.map(ii=>ba(diff,ii)).filter(Number.isFinite).sort((a,b)=>a-b);return {delta:ba(diff,ix),lower:bt[Math.floor(bt.length*.05)],repairs:diff.filter(v=>v===1).length,harms:diff.filter(v=>v===-1).length,flips:dec[j].filter((v,i)=>v!==dec[b][i]).length}}return {name,train:tr.length,support:new Set(tr.map(x=>x.k[j])).size,ba:ba(ok,ix),raw:sum(ok)/ok.length,vsLAST:cmp(0),vsWORD:cmp(1),vsORBIT:cmp(2),vsAGE:cmp(3),vsLAG:cmp(7),vsREL:cmp(5),vsDISAGE:cmp(8)}});out.push({lo,hi,n:y.length,relations:te.filter(x=>x.r!==0&&!(x.r&1)).length,disjointDifferent:te.filter(x=>x.dr!==x.r).length,disjointNonidentical:te.filter(x=>x.dr!==0&&!(x.dr&1)).length,classes:[0,1].map(k=>y.filter(v=>v===k).length),results})}return {fixtures,checks,orbits:[...orbits],masks:[...relationMasks].sort((a,b)=>a-b),ambiguous,relationDifferent,disjointDifferent,windows:out}}
if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(run(require("fs").readFileSync(process.argv[2],"utf8")),null,2));
