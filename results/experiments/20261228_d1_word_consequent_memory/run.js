function run(raw){
const A=(x,m)=>{if(!x)throw Error(m)};let h=0xcbf29ce484222325n;for(let i=0;i<raw.length;i++)h=((h^BigInt(raw.charCodeAt(i)))*0x100000001b3n)&0xffffffffffffffffn;A(h.toString(16)==="8bc16902c74ab2e0","hash");
const rows=raw.trimEnd().split("\n").slice(1).map(l=>{let a=l.split(",");return {d:Date.parse(a[0].replace(" ","T")),o:+a[1],h:+a[2],l:+a[3],c:+a[4]}});A(rows.length===3653&&rows[0].d===Date.UTC(2012,0,1)&&rows.at(-1).d===Date.UTC(2021,11,31),"dates");A(rows.every((r,i)=>r.l>0&&r.l<=Math.min(r.o,r.c)&&Math.max(r.o,r.c)<=r.h&&(!i||r.d-rows[i-1].d===86400000)),"grid");

const sum=a=>a.reduce((x,y)=>x+y,0);function rng(seed){return()=>{seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return(seed>>>0)/4294967296}}




function word(v,t){return v[t-3]*8+v[t-2]*4+v[t-1]*2+v[t]}
function rotate(k){return (k&1)|((k&8)>>2)|((k&6)<<1)} // rotate first three bits, preserve latest sign
function encode(v){
 const hist=Array.from({length:16},()=>[]),out=[];
 for(let t=3;t<v.length;t++){
   const k=word(v,t),last=v[t],h=hist[k],r=hist[rotate(k)];
   // A previous origin t-1 becomes resolved now, before the next forecast.
   if(t>=4)hist[word(v,t-1)].push([t-1,v[t]]);
   const a=h.at(-1),d=h.findLast(x=>x[0]<=t-4),b=r.at(-1);
   const one=x=>x?1+x[1]:0;
   const age=a?(t-a[0]<=8?1:t-a[0]<=32?2:3):0;
   const mem=h.slice(-3);const majority=mem.length===3?(sum(mem.map(x=>2*x[1]-1))>0?2:1):0;
   out[t]=[last,k,3*last+one(a),3*last+one(d),3*last+one(b),3*last+majority,12*last+3*age+one(a),9*k+3*age+one(a)];
 }
 return out;
}
function oracle(v,t){const k=word(v,t),h=[],d=[],r=[];for(let i=3;i<t;i++){let x=[i,v[i+1]];if(word(v,i)===k){h.push(x);if(i<=t-4)d.push(x)}if(word(v,i)===rotate(k))r.push(x);}
 const a=h.at(-1),b=r.at(-1),z=d.at(-1),one=x=>x?1+x[1]:0,age=a?(t-a[0]<=8?1:t-a[0]<=32?2:3):0,mem=h.slice(-3),majority=mem.length===3?(sum(mem.map(x=>2*x[1]-1))>0?2:1):0,last=v[t];
 return [last,k,3*last+one(a),3*last+one(z),3*last+one(b),3*last+majority,12*last+3*age+one(a),9*k+3*age+one(a)];
}
let fixtures=0;for(let u=0;u<2**10;u++){let v=Array.from({length:10},(_,i)=>(u>>i)&1);let a=encode(v);for(let t=3;t<v.length;t++){A(String(a[t])===String(oracle(v,t)),"oracle");A(String(a[t])===String(encode(v.slice(0,t+1))[t]),"prefix");fixtures+=2}}
const v=rows.slice(1).map((z,i)=>+(z.c>rows[i].c)),tokens=encode(v);let cases=[];
for(let t=67;t<v.length-1;t++){let q=tokens[t],prev=tokens[t-1];cases.push({k:[...q.slice(0,7),12*q[1]+q[6]%12,3*v[t]+prev[2]%3,3*v[t]+(v[t-1]+1)],y:v[t+1],d:rows[t+2].d,available:+(q[2]%3!==0),disjoint:+(q[3]%3!==0),rotavailable:+(q[4]%3!==0)})}
let names=["LAST","WORD4","CONSEQUENT","DISJOINT","ROT-CONSEQUENT","MAJ3","AGE-CONSEQUENT","WORD-AGE-CONSEQUENT","LAG-CONSEQUENT","LAG-SIGN"];let sizes=[2,16,6,6,6,6,24,192,6,6];
function fit(xs,j){let f=[0,1].map(y=>{let a=Array(sizes[j]).fill(4/sizes[j]);for(let x of xs)if(x.y===y)a[x.k[j]]++;let n=sum(a);return a.map(v=>v/n)});return f[1].map((v,i)=>v/(v+f[0][i]))}
let out=[];for(let lo of [2015,2016,2017,2018,2019,2020]){let hi=lo===2020?2022:lo+1,tr=cases.filter(x=>x.d<Date.UTC(lo,0,1)),te=cases.filter(x=>x.d>=Date.UTC(lo,0,1)&&x.d<Date.UTC(hi,0,1));let probs=names.map((_,j)=>{let p=fit(tr,j);return te.map(x=>p[x.k[j]])}),y=te.map(x=>x.y),ix=y.map((_,i)=>i),dec=probs.map(p=>p.map(v=>+(v>.5)));let r=rng(20261228+lo);
function ba(v,ii){let n=[0,0],k=[0,0];for(let i of ii){n[y[i]]++;k[y[i]]+=v[i]}return(k[0]/n[0]+k[1]/n[1])/2}
let boots=Array.from({length:1000},()=>{let ii=[];while(ii.length<y.length){let k=Math.floor(r()*y.length);for(let z=0;z<30&&ii.length<y.length;z++)ii.push((k+z)%y.length)}return ii});


let results=names.map((name,j)=>{let ok=dec[j].map((v,i)=>+(v===y[i]));function cmp(b){let diff=ok.map((v,i)=>v-+(dec[b][i]===y[i])),bt=boots.map(ii=>ba(diff,ii)).filter(Number.isFinite).sort((a,b)=>a-b);return {delta:ba(diff,ix),raw_delta:sum(diff)/diff.length,lower:bt[Math.floor(bt.length*.05)],repairs:[0,1].map(k=>diff.filter((v,i)=>v===1&&y[i]===k).length),harms:[0,1].map(k=>diff.filter((v,i)=>v===-1&&y[i]===k).length),flips:dec[j].filter((v,i)=>v!==dec[b][i]).length}}return {name,train:tr.length,support:new Set(tr.map(x=>x.k[j])).size,ba:ba(ok,ix),balanced_nll:ba(probs[j].map((p,i)=>-Math.log(y[i]?p:1-p)),ix),vsLast:cmp(0),vsWORD:cmp(1),vsCONSEQ:cmp(2),vsDISJOINT:cmp(3),vsROT:cmp(4),vsLAG:cmp(8),vsLAGSIGN:cmp(9)}});out.push({lo,hi,n:y.length,availability:[sum(te.map(x=>x.available)),sum(te.map(x=>x.disjoint)),sum(te.map(x=>x.rotavailable))],consequent_differences:[3,4,5,8,9].map(j=>te.filter(x=>x.k[2]!==x.k[j]).length),classes:[0,1].map(k=>y.filter(v=>v===k).length),results})}return {fixtures,windows:out}}
if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(run(require("fs").readFileSync(process.argv[2],"utf8")),null,2));
