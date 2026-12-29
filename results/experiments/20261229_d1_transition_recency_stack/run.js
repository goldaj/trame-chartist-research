function run(raw){
const A=(x,m)=>{if(!x)throw Error(m)};let h=0xcbf29ce484222325n;for(let i=0;i<raw.length;i++)h=((h^BigInt(raw.charCodeAt(i)))*0x100000001b3n)&0xffffffffffffffffn;A(h.toString(16)==="8bc16902c74ab2e0","hash");
function cents(s){A(/^\d+(?:\.\d{1,2})?$/.test(s),"decimal");let [a,b=""]=s.split(".");return 100*Number(a)+Number((b+"00").slice(0,2))}
const rows=raw.trimEnd().split("\n").slice(1).map(l=>{let a=l.split(",");return {d:Date.parse(a[0].replace(" ","T")),o:cents(a[1]),h:cents(a[2]),l:cents(a[3]),c:cents(a[4]),v:Math.round(Number(a[5])*1e8)}});A(rows.length===3653&&rows[0].d===Date.UTC(2012,0,1)&&rows.at(-1).d===Date.UTC(2021,11,31),"dates");A(rows.every((r,i)=>Number.isSafeInteger(r.v)&&r.v>=0&&r.l>0&&r.l<=Math.min(r.o,r.c)&&Math.max(r.o,r.c)<=r.h&&(!i||r.d-rows[i-1].d===86400000)),"grid");

const sum=a=>a.reduce((x,y)=>x+y,0);function rng(seed){return()=>{seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return(seed>>>0)/4294967296}}


















const NAMES=["LAST","COUNT8","MASK","NEW2","RECENT","FIRST","ROT","REVERSE-PREFIX","AGE"];
const K=[2,18,32,50,1250,1250,1250,1250,32];
function encode(order,n=4){let k=0;for(let j=0;j<n;j++)k=5*k+(j<order.length?order[j]+1:0);return k}
function stack(w){let e=[];for(let j=1;j<w.length;j++)e.push(2*w[j-1]+w[j]);let last=[],first=[];for(let x of e)if(!first.includes(x))first.push(x);for(let x of e.slice().reverse())if(!last.includes(x))last.push(x);return {first,last,mask:first.reduce((a,v)=>a|(1<<v),0),age:e.length-1-e.lastIndexOf(e.at(-1),e.length-2)}}
function feature(w){let l=w.at(-1),s=stack(w),rot=stack([...w.slice(1,-1),w[0],l]),rev=stack([...w.slice(0,-1).reverse(),l]);return [l,9*l+sum(w.slice(-8)),16*l+s.mask,25*l+encode(s.last,2),625*l+encode(s.last),625*l+encode(s.first),625*l+encode(rot.last),625*l+encode(rev.last),16*l+Math.min(15,s.age)]}
let fixtures=0,distinct=new Set;for(let i=0;i<65536;i++){let w=Array.from({length:16},(_,j)=>(i>>j)&1),s=stack(w),v=feature(w);A(v.every((x,j)=>x>=0&&x<K[j]),"range");A(s.last.length===s.first.length&&s.first.every(x=>s.last.includes(x))&&s.last[0]===2*w[14]+w[15],"recency");const positions=s.last.map(x=>{let k=-1;for(let j=1;j<w.length;j++)if(2*w[j-1]+w[j]===x)k=j;return k});A(positions.every((p,j)=>!j||p<positions[j-1]),"order");distinct.add(v[4]);fixtures++}
let cases=[],prefix=0;function f(i,rs){let w=Array.from({length:16},(_,j)=>+(rs[i-15+j].c>rs[i-16+j].c));return feature(w)}for(let i=32;i<rows.length-1;i++){let v=f(i,rows);if(i%31===0){A(JSON.stringify(v)===JSON.stringify(f(i,rows.slice(0,i+1))),"prefix");prefix++}cases.push({d:rows[i+1].d,y:+(rows[i+1].c>rows[i].c),v})}
function fit(tr,j){let n=[0,0],c=Array.from({length:2},()=>Array(K[j]).fill(0));for(let z of tr){n[z.y]++;c[z.y][z.v[j]]++}A(c.every((a,y)=>sum(a)===n[y]),"mass");return c[0].map((x,k)=>+((c[1][k]+4/K[j])/(n[1]+4)>(x+4/K[j])/(n[0]+4)))}
let windows=[];for(let lo=2015;lo<=2020;lo++){const hi=lo===2020?2022:lo+1,bound=Date.UTC(lo-1,0,1),start=Date.UTC(lo,0,1),end=Date.UTC(hi,0,1),tr=cases.filter(x=>x.d<bound),cal=cases.filter(x=>x.d>=bound&&x.d<start),te=cases.filter(x=>x.d>=start&&x.d<end);A(tr.at(-1).d<cal[0].d&&cal.at(-1).d<te[0].d,"split");let tables=NAMES.map((_,j)=>fit(tr,j)),all=tables.map((t,j)=>te.map(z=>t[z.v[j]])),y=te.map(z=>z.y),ix=y.map((_,i)=>i),rd=rng(20261229+lo),boots=Array.from({length:1000},()=>{let ii=[];while(ii.length<y.length){let k=Math.floor(rd()*y.length);for(let j=0;j<30&&ii.length<y.length;j++)ii.push((k+j)%y.length)}return ii});
 function ba(v,ii){let n=[0,0],k=[0,0];for(let i of ii){n[y[i]]++;k[y[i]]+=v[i]}return(k[0]/n[0]+k[1]/n[1])/2}
 let results=all.map((d,j)=>{let ok=d.map((v,i)=>+(v===y[i]));function compare(b){let dd=ok.map((v,i)=>v-+(all[b][i]===y[i])),bt=boots.map(ii=>ba(dd,ii)).filter(Number.isFinite).sort((a,b)=>a-b);return{delta:ba(dd,ix),lower:bt[Math.floor(bt.length*.05)],repairs:dd.filter(v=>v===1).length,harms:dd.filter(v=>v===-1).length,flips:d.filter((v,i)=>v!==all[b][i]).length}}return{name:NAMES[j],ba:ba(ok,ix),vsLAST:compare(0),vsMASK:compare(2),vsFIRST:compare(5),vsROT:compare(6),vsREVERSE:compare(7)}});let diag={trainDistinct:NAMES.map((_,j)=>new Set(tr.map(z=>z.v[j])).size),testDistinct:NAMES.map((_,j)=>new Set(te.map(z=>z.v[j])).size),testUnseen:NAMES.map((_,j)=>{let s=new Set(tr.map(z=>z.v[j]));return te.filter(z=>!s.has(z.v[j])).length}),orderChanged:te.filter(z=>z.v[4]!==z.v[5]).length,rotChanged:te.filter(z=>z.v[4]!==z.v[6]).length,reverseChanged:te.filter(z=>z.v[4]!==z.v[7]).length};
 windows.push({lo,hi,n:te.length,train:tr.length,diag,results});}return{fixtures,possibleRecent:distinct.size,prefix,windows}}
if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(run(require("fs").readFileSync(process.argv[2],"utf8")),null,2));
