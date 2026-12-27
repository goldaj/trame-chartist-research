function run(raw){
const A=(x,m)=>{if(!x)throw Error(m)};
let h=0xcbf29ce484222325n;for(let i=0;i<raw.length;i++)h=((h^BigInt(raw.charCodeAt(i)))*0x100000001b3n)&0xffffffffffffffffn;A(h.toString(16)==="8bc16902c74ab2e0","hash");
const rows=raw.trimEnd().split("\n").slice(1).map(l=>{let a=l.split(",");return {d:Date.parse(a[0].replace(" ","T")),c:+a[4]}});A(rows.length===3653&&rows[0].d===Date.UTC(2012,0,1)&&rows.at(-1).d===Date.UTC(2021,11,31),"dates");A(rows.every((r,i)=>r.c>0&&(!i||r.d-rows[i-1].d===86400000)),"grid");
const s=rows.slice(1).map((r,i)=>+(r.c>rows[i].c));
const cases=[];for(let t=7;t<s.length-1;t++)cases.push({w:s.slice(t-7,t+1),y:s[t+1],d:rows[t+2].d});
const H=[["NONE",Infinity,Infinity],["SYM365",365,365],["SYM730",730,730],["RECENT0",365,Infinity],["RECENT1",Infinity,365],["MIX365730",365,730]];
const alph=[{name:"LAST",n:2,key:w=>w[7]},{name:"BAGLAST",n:18,key:w=>w[7]*9+w.reduce((a,b)=>a+b,0)}];
function fit(xs,a,half,origin){let c=[0,1].map(()=>Array(a.n).fill(.5));for(let x of xs){A(x.d<origin,"future");c[x.y][a.key(x.w)]+=2**(-(origin-x.d)/86400000/half[x.y]);}return c.map(t=>{let s=t.reduce((a,b)=>a+b,0);return t.map(v=>v/s)})}
function predict(f,k){return +(f[1][k]>f[0][k])}
const toy=[{w:Array(8).fill(0),d:0,y:0},{w:Array(8).fill(1),d:0,y:1},{w:Array(8).fill(1),d:86400000,y:0},{w:Array(8).fill(0),d:86400000,y:1}];
for(let a of alph)for(let [n,h0,h1] of H){let f=fit(toy,a,[h0,h1],2*86400000),rev=fit(toy.map(x=>({...x,y:1-x.y})),a,[h1,h0],2*86400000);for(let y of [0,1]){A(Math.abs(f[y].reduce((a,b)=>a+b,0)-1)<1e-12,"norm");A(f[y].every((v,k)=>v===rev[1-y][k]),"sym")}}
let windows=[];
for(const [lo,hi] of [[2015,2016],[2016,2017],[2017,2018],[2018,2019],[2019,2020],[2020,2022]]){
let origin=Date.UTC(lo,0,1),tr=cases.filter(x=>x.d<origin),te=cases.filter(x=>x.d>=origin&&x.d<Date.UTC(hi,0,1)),y=te.map(x=>x.y);
A(tr.at(-1).d<te[0].d&&te.length>=365,"split");let dec=alph.flatMap(a=>H.map(([name,h0,h1])=>{let f=fit(tr,a,[h0,h1],origin);return {name:a.name+"-"+name,dec:te.map(x=>predict(f,a.key(x.w)))}}));
let counts=[0,0],rawCounts=[[.5,.5],[.5,.5]];for(let x of tr)rawCounts[x.y][x.w[7]]++;A(te.every((x,i)=>dec[0].dec[i]===+(rawCounts[1][x.w[7]]/(rawCounts[1][0]+rawCounts[1][1])>rawCounts[0][x.w[7]]/(rawCounts[0][0]+rawCounts[0][1]))),"parity");
const ix=te.map((_,i)=>i),ba=(d,ix)=>{let n=[0,0],k=[0,0];for(let i of ix){n[y[i]]++;k[y[i]]+=d[i]}return(k[0]/n[0]+k[1]/n[1])/2};let seed=20261227+lo;function rng(){seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return(seed>>>0)/4294967296}let boots=Array.from({length:1000},()=>{let ix=[];while(ix.length<te.length){let j=Math.floor(rng()*te.length);for(let z=0;z<30&&ix.length<te.length;z++)ix.push((j+z)%te.length)}return ix});
function cmp(d,b){let delta=d.map((v,i)=>+(v===y[i])-+(b[i]===y[i])),bt=boots.map(ii=>ba(delta,ii)).filter(Number.isFinite).sort((a,b)=>a-b);return {delta:ba(delta,ix),lower:bt[Math.floor(bt.length*.05)],flips:d.filter((v,i)=>v!==b[i]).length,repairs:delta.filter(v=>v===1).length,harms:delta.filter(v=>v===-1).length}}
let results=dec.map(({name,dec:d},j)=>({name,ba:ba(d.map((v,i)=>+(v===y[i])),ix),vsLAST:cmp(d,dec[0].dec),vsOwn:cmp(d,dec[j<6?0:6].dec),vsSym365:cmp(d,dec[j<6?1:7].dec)}));windows.push({lo,hi,train:tr.length,test:te.length,results})}return {fixtures:"PASS",data_fnv1a64:h.toString(16),windows}}
if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(run(require("fs").readFileSync(process.argv[2],"utf8")),null,2));