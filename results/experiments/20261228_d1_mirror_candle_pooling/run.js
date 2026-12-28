function run(raw){
const A=(x,m)=>{if(!x)throw Error(m)};let h=0xcbf29ce484222325n;for(let i=0;i<raw.length;i++)h=((h^BigInt(raw.charCodeAt(i)))*0x100000001b3n)&0xffffffffffffffffn;A(h.toString(16)==="8bc16902c74ab2e0","hash");
function cents(s){A(/^\d+(?:\.\d{1,2})?$/.test(s),"decimal");let [a,b=""]=s.split(".");return 100*Number(a)+Number((b+"00").slice(0,2))}
const rows=raw.trimEnd().split("\n").slice(1).map(l=>{let a=l.split(",");return {d:Date.parse(a[0].replace(" ","T")),o:cents(a[1]),h:cents(a[2]),l:cents(a[3]),c:cents(a[4]),v:Math.round(Number(a[5])*1e8)}});A(rows.length===3653&&rows[0].d===Date.UTC(2012,0,1)&&rows.at(-1).d===Date.UTC(2021,11,31),"dates");A(rows.every((r,i)=>Number.isSafeInteger(r.v)&&r.v>=0&&r.l>0&&r.l<=Math.min(r.o,r.c)&&Math.max(r.o,r.c)<=r.h&&(!i||r.d-rows[i-1].d===86400000)),"grid");

const sum=a=>a.reduce((x,y)=>x+y,0);function rng(seed){return()=>{seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return(seed>>>0)/4294967296}}






function features(z,p){let s=Math.sign(z.c-p),b=Math.sign(z.c-z.o),w=Math.sign((z.h-Math.max(z.c,z.o))-(Math.min(z.c,z.o)-z.l));return [s,b,w]}
function code(f){return 9*(f[0]+1)+3*(f[1]+1)+f[2]+1}
let fixtures=0,legal=new Set();for(let l=0;l<=4;l++)for(let h=l;h<=4;h++)for(let o=l;o<=h;o++)for(let c=l;c<=h;c++)for(let p=0;p<=4;p++){let z={o,c,h,l},f=features(z,p),g=features({o:4-o,c:4-c,h:4-l,l:4-h},4-p);A(g.every((x,i)=>x===-f[i]),"mirror");A(code(g)===26-code(f),"mirror code");legal.add(code(f));fixtures++}
const cases=[];for(let t=19;t<rows.length-1;t++){let z=rows[t],f=features(z,rows[t-1].c),y=Math.sign(rows[t+1].c-z.c);cases.push({f,y:+(y>0),zero:y===0,d:rows[t+1].d})}
const names=["LAST","TERNARY","BODY","WICK","JOINT","MIRROR-LAST","MIRROR-BODY","MIRROR-WICK","MIRROR-JOINT","MIRROR-JOINT-DUP"],sizes=[2,3,9,9,27,3,9,9,27,27];
function key(f,j){let i=j>=5?j===5?1:j===6?2:j===7?3:4:j;if(i===0)return +(f[0]>0);if(i===1)return f[0]+1;if(i===2)return 3*(f[0]+1)+f[1]+1;if(i===3)return 3*(f[0]+1)+f[2]+1;return code(f)}
function fit(xs,j){let a=[0,1].map(()=>Array(sizes[j]).fill(4/sizes[j]));for(let x of xs){a[x.y][key(x.f,j)]++;if(j>=5){if(!x.zero)a[1-x.y][key(x.f.map(v=>-v),j)]++;else a[x.y][key(x.f,j)]++}if(j===9){/* duplicate identical empirical mass with unreflected second copy: separate from symmetrization below */}}
if(j===9){a=[0,1].map(()=>Array(sizes[j]).fill(4/sizes[j]));for(let x of xs)a[x.y][key(x.f,j)]+=2}
let p=a.map(r=>{let n=sum(r);return r.map(v=>v/n)});return p[1].map((v,i)=>v/(v+p[0][i]))}
let out=[];for(let lo of [2015,2016,2017,2018,2019,2020]){let hi=lo===2020?2022:lo+1,tr=cases.filter(x=>x.d<Date.UTC(lo,0,1)),te=cases.filter(x=>x.d>=Date.UTC(lo,0,1)&&x.d<Date.UTC(hi,0,1));let probs=names.map((_,j)=>{let p=fit(tr,j);return te.map(x=>p[key(x.f,j)])}),y=te.map(x=>x.y),ix=y.map((_,i)=>i),dec=probs.map(p=>p.map(v=>+(v>.5)));let r=rng(20261228+lo);
function ba(v,ii){let n=[0,0],k=[0,0];for(let i of ii){n[y[i]]++;k[y[i]]+=v[i]}return(k[0]/n[0]+k[1]/n[1])/2}
let boots=Array.from({length:1000},()=>{let ii=[];while(ii.length<y.length){let k=Math.floor(r()*y.length);for(let z=0;z<30&&ii.length<y.length;z++)ii.push((k+z)%y.length)}return ii});
let results=names.map((name,j)=>{let ok=dec[j].map((v,i)=>+(v===y[i]));function cmp(b){let diff=ok.map((v,i)=>v-+(dec[b][i]===y[i])),bt=boots.map(ii=>ba(diff,ii)).filter(Number.isFinite).sort((a,b)=>a-b);return {delta:ba(diff,ix),lower:bt[Math.floor(bt.length*.05)],repairs:diff.filter(v=>v===1).length,harms:diff.filter(v=>v===-1).length,flips:dec[j].filter((v,i)=>v!==dec[b][i]).length}}return {name,train:tr.length,support:new Set(tr.map(x=>key(x.f,j))).size,ba:ba(ok,ix),raw:sum(ok)/ok.length,vsLAST:cmp(0),vsNATIVE:cmp(j>=5&&j<=8?j-4:4),vsDUP:cmp(9)}});out.push({lo,hi,n:y.length,trainZero:tr.filter(x=>x.zero).length,testZero:te.filter(x=>x.zero).length,classes:[0,1].map(k=>y.filter(v=>v===k).length),results})}return {fixtures,legal:[...legal].sort((a,b)=>a-b),windows:out}}
if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(run(require("fs").readFileSync(process.argv[2],"utf8")),null,2));
