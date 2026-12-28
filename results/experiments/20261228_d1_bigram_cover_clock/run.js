function run(raw){
const A=(x,m)=>{if(!x)throw Error(m)};let h=0xcbf29ce484222325n;for(let i=0;i<raw.length;i++)h=((h^BigInt(raw.charCodeAt(i)))*0x100000001b3n)&0xffffffffffffffffn;A(h.toString(16)==="8bc16902c74ab2e0","hash");
function cents(s){A(/^\d+(?:\.\d{1,2})?$/.test(s),"decimal");let [a,b=""]=s.split(".");return 100*Number(a)+Number((b+"00").slice(0,2))}
const rows=raw.trimEnd().split("\n").slice(1).map(l=>{let a=l.split(",");return {d:Date.parse(a[0].replace(" ","T")),o:cents(a[1]),h:cents(a[2]),l:cents(a[3]),c:cents(a[4]),v:Math.round(Number(a[5])*1e8)}});A(rows.length===3653&&rows[0].d===Date.UTC(2012,0,1)&&rows.at(-1).d===Date.UTC(2021,11,31),"dates");A(rows.every((r,i)=>Number.isSafeInteger(r.v)&&r.v>=0&&r.l>0&&r.l<=Math.min(r.o,r.c)&&Math.max(r.o,r.c)<=r.h&&(!i||r.d-rows[i-1].d===86400000)),"grid");

const sum=a=>a.reduce((x,y)=>x+y,0);function rng(seed){return()=>{seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return(seed>>>0)/4294967296}}










function mask(a){let m=0;for(let i=1;i<a.length;i++)m|=1<<(2*a[i-1]+a[i]);return m}
function emit(a){let m=0,k=a.length-1;for(;k>0;k--){m|=1<<(2*a[k-1]+a[k]);if(m===15)break}let start=m===15?k-1:0,b=a.slice(start),n=b.length,clock=m!==15?4:n<=5?0:n<=8?1:n<=12?2:3;return{n,clock,edge:2*b[0]+b[1],count:3*sum(b)<=n?0:3*sum(b)<=2*n?1:2,mask:m}}
function key(a,b){let l=a.at(-1),q=emit(a),p=emit(b);return[l,5*l+q.clock,20*l+4*q.clock+q.edge,15*l+3*q.clock+q.count,4*l+2*a[8]+a[9],20*l+4*p.clock+p.edge,16*l+q.mask]}
const names=["LAST","CLOCK","EDGE","COUNT","FIX8","LAG","MASK"],sizes=[2,10,40,30,8,40,32];
let fixtures=0,complete=0,hist=Array(17).fill(0),edgeByClock=Array.from({length:5},()=>new Set),contentByClock=Array.from({length:5},()=>new Set);
for(let z=0;z<65536;z++){let a=Array.from({length:16},(_,i)=>(z>>i)&1),q=emit(a),v=emit(a.map(x=>1-x)),b=a.slice(16-q.n);A(q.mask===mask(b),"mask");A(q.mask!==15?q.n===16:mask(b.slice(1))!==15,"minimal");A(q.n===v.n&&q.clock===v.clock&&q.edge===3-v.edge,"complement");A(v.mask===((q.mask&1)<<3|(q.mask&2)<<1|(q.mask&4)>>1|(q.mask&8)>>3),"mask complement");A(q.mask===15||q.n===16,"cover");hist[q.n]++;complete+=q.mask===15;edgeByClock[q.clock].add(q.edge);contentByClock[q.clock].add(q.count);fixtures++}
A(edgeByClock.some(x=>x.size>1)&&contentByClock.some(x=>x.size>1),"not alias");
const dirs=rows.slice(1).map((x,i)=>+(x.c>rows[i].c));const cases=[];
for(let t=17;t<rows.length-1;t++){let a=dirs.slice(t-16,t),b=dirs.slice(t-17,t-1);let k=key(a,b),q=emit(a);cases.push({k,y:dirs[t],d:rows[t+1].d,len:q.n,complete:q.mask===15})}
A(cases.every(c=>c.k.every((k,j)=>k>=0&&k<sizes[j])),"alphabet");
let out=[];for(let lo of [2015,2016,2017,2018,2019,2020]){let hi=lo===2020?2022:lo+1,tr=cases.filter(x=>x.d<Date.UTC(lo,0,1)),te=cases.filter(x=>x.d>=Date.UTC(lo,0,1)&&x.d<Date.UTC(hi,0,1)),y=te.map(x=>x.y),ix=y.map((_,i)=>i),r=rng(20261228+lo),all=[];function ba(v,ii){let n=[0,0],k=[0,0];for(let i of ii){n[y[i]]++;k[y[i]]+=v[i]}return(k[0]/n[0]+k[1]/n[1])/2}
let boots=Array.from({length:1000},()=>{let ii=[];while(ii.length<y.length){let k=Math.floor(r()*y.length);for(let z=0;z<30&&ii.length<y.length;z++)ii.push((k+z)%y.length)}return ii});
for(let j=0;j<names.length;j++){let s=sizes[j],a=Array.from({length:2},()=>Array(s).fill(0));for(let x of tr)a[x.y][x.k[j]]++;let p=te.map(x=>{let k=x.k[j],u=(a[0][k]+4/s)/(sum(a[0])+4),v=(a[1][k]+4/s)/(sum(a[1])+4);return v/(u+v)});A(p.every(x=>Number.isFinite(x)&&x>0&&x<1),"prob");all.push({d:p.map(x=>+(x>.5)),p,trainSupport:a[0].filter((x,k)=>x+a[1][k]>0).length,unseen:te.filter(x=>a[0][x.k[j]]+a[1][x.k[j]]===0).length})}
let results=all.map((a,j)=>{const ok=a.d.map((v,i)=>+(v===y[i]));function compare(b){let diff=ok.map((v,i)=>v-+(all[b].d[i]===y[i])),bt=boots.map(ii=>ba(diff,ii)).filter(Number.isFinite).sort((a,b)=>a-b);return {delta:ba(diff,ix),lower:bt[Math.floor(bt.length*.05)],repairs:diff.filter(v=>v===1).length,harms:diff.filter(v=>v===-1).length,flips:a.d.filter((v,i)=>v!==all[b].d[i]).length}}return {name:names[j],ba:ba(ok,ix),nll:-sum(a.p.map((p,i)=>Math.log(y[i]?p:1-p)))/y.length,trainSupport:a.trainSupport,unseen:a.unseen,vsLAST:compare(0),vsCLOCK:compare(1),vsCOUNT:compare(3),vsFIX8:compare(4),vsLAG:compare(5),vsMASK:compare(6)}});out.push({lo,hi,n:y.length,train:tr.length,closed:te.filter(x=>x.complete).length,durations:Array.from({length:17},(_,j)=>te.filter(x=>x.len===j).length),classes:[0,1].map(k=>y.filter(v=>v===k).length),results})}

return{fixtures,complete,hist,edgeByClock:edgeByClock.map(x=>[...x].sort()),contentByClock:contentByClock.map(x=>[...x].sort()),windows:out}}
if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(run(require("fs").readFileSync(process.argv[2],"utf8")),null,2));
