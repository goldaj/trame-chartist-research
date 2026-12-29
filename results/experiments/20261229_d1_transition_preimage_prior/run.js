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

const js=[2,4,5,6],modes=["NOM","LEGAL","WORD","TRAIN-MARGINAL"];let support=K.map(k=>Array(k).fill(0));
let fixtures=0;for(let i=0;i<65536;i++){let w=Array.from({length:16},(_,j)=>(i>>j)&1),v=feature(w),s=stack(w);A(v.every((x,j)=>x>=0&&x<K[j]),"range");A(s.last.length===s.first.length&&s.first.every(x=>s.last.includes(x))&&s.last[0]===2*w[14]+w[15],"recency");v.forEach((x,j)=>support[j][x]++);fixtures++}
A(support.every(a=>sum(a)===65536),"mass");
const arms=[{name:"LAST",j:0,m:"NOM"},{name:"COUNT8",j:1,m:"NOM"},...modes.flatMap(m=>js.map(j=>({name:NAMES[j]+"-"+m,j,m})))];
let cases=[],prefix=0;function f(i,rs){let w=Array.from({length:16},(_,j)=>+(rs[i-15+j].c>rs[i-16+j].c));return feature(w)}for(let i=32;i<rows.length-1;i++){let v=f(i,rows);if(i%31===0){A(JSON.stringify(v)===JSON.stringify(f(i,rows.slice(0,i+1))),"prefix");prefix++}cases.push({d:rows[i+1].d,y:+(rows[i+1].c>rows[i].c),v})}
function fit(tr,{j,m}){let n=[0,0],c=Array.from({length:2},()=>Array(K[j]).fill(0));for(let z of tr){n[z.y]++;c[z.y][z.v[j]]++}A(c.every((a,y)=>sum(a)===n[y]),"mass");let k=support[j].filter(x=>x>0).length;
 let prior=Array.from({length:K[j]},(_,i)=>m==="NOM"?4/K[j]:m==="LEGAL"?4*+(support[j][i]>0)/k:m==="WORD"?4*support[j][i]/65536:4*(c[0][i]+c[1][i])/tr.length);A(Math.abs(sum(prior)-4)<1e-8,"prior mass");
 return c[0].map((x,i)=>+((c[1][i]+prior[i])/(n[1]+4)>(x+prior[i])/(n[0]+4)))}
let windows=[];for(let lo=2015;lo<=2020;lo++){const hi=lo===2020?2022:lo+1,bound=Date.UTC(lo-1,0,1),start=Date.UTC(lo,0,1),end=Date.UTC(hi,0,1),tr=cases.filter(x=>x.d<bound),cal=cases.filter(x=>x.d>=bound&&x.d<start),te=cases.filter(x=>x.d>=start&&x.d<end);A(tr.at(-1).d<cal[0].d&&cal.at(-1).d<te[0].d,"split");let tables=arms.map(a=>fit(tr,a)),all=tables.map((t,i)=>te.map(z=>t[z.v[arms[i].j]])),y=te.map(z=>z.y),ix=y.map((_,i)=>i),rd=rng(20261229+lo),n=y.length,cls=[y.filter(x=>x===0).length,y.filter(x=>x===1).length];
 let boots=Array.from({length:1000},()=>{let ii=[];while(ii.length<n){let k=Math.floor(rd()*n);for(let j=0;j<30&&ii.length<n;j++)ii.push((k+j)%n)}let ns=[0,0],a=new Float64Array(n);for(let i of ii){a[i]++;ns[y[i]]++}A(ns.every(x=>x>0),"nonexistent class");for(let i=0;i<n;i++)a[i]/=2*ns[y[i]];return a});
 const ba=v=>v.reduce((a,x,i)=>a+x/(2*cls[y[i]]),0);
 let results=all.map((d,j)=>{let ok=d.map((v,i)=>+(v===y[i]));function compare(b){let dd=ok.map((v,i)=>v-+(all[b][i]===y[i])),pos=ix.filter(i=>dd[i]===1),neg=ix.filter(i=>dd[i]===-1);let bt=boots.map(w=>{let s=0;for(let i of pos)s+=w[i];for(let i of neg)s-=w[i];return s}).sort((a,b)=>a-b);return{delta:ba(dd),lower:bt[50],repairs:pos.length,harms:neg.length,flips:pos.length+neg.length}}let a=arms[j],b=arms.findIndex(z=>z.j===a.j&&z.m==="NOM"),rot=arms.findIndex(z=>z.j===6&&z.m===a.m),mask=arms.findIndex(z=>z.j===2&&z.m===a.m);return{name:a.name,ba:ba(ok),vsLAST:compare(0),vsNOM:compare(b),vsROT:compare(rot),vsMASK:compare(mask)}});windows.push({lo,hi,n,train:tr.length,results})}return{fixtures,prefix,legalSupport:support.map(x=>x.filter(v=>v>0).length),windows}}
if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(run(require("fs").readFileSync(process.argv[2],"utf8")),null,2));
