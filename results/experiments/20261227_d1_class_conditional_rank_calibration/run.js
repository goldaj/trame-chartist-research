function run(raw){
const A=(x,m)=>{if(!x)throw Error(m)};
let h=0xcbf29ce484222325n;for(let i=0;i<raw.length;i++)h=((h^BigInt(raw.charCodeAt(i)))*0x100000001b3n)&0xffffffffffffffffn;A(h.toString(16)==="8bc16902c74ab2e0","hash");
const rows=raw.trimEnd().split("\n").slice(1).map(l=>{let a=l.split(",");return {d:Date.parse(a[0].replace(" ","T")),c:+a[4]}});A(rows.length===3653&&rows[0].d===Date.UTC(2012,0,1)&&rows.at(-1).d===Date.UTC(2021,11,31),"dates");A(rows.every((r,i)=>r.c>0&&(!i||r.d-rows[i-1].d===86400000)),"grid");
const s=rows.slice(1).map((r,i)=>+(r.c>rows[i].c));
const cases=[];for(let t=7;t<s.length-1;t++){let w=s.slice(t-7,t+1);cases.push({k:[w[7],w.reduce((a,b)=>a+b,0),w.reduce((a,b)=>a*2+b,0)],y:s[t+1],d:rows[t+2].d})}
const sizes=[2,9,256],names=["LAST","BAG","WORD"],sum=a=>a.reduce((a,b)=>a+b,0),tiny=1e-12;
function fit(xs,j){let f=[0,1].map(()=>Array(sizes[j]).fill(.5));xs.forEach(x=>f[x.y][x.k[j]]++);return f.map(a=>{let z=sum(a);return a.map(v=>v/z)})}
function scores(f,x){return Math.log(f[1][x]/f[0][x])}
function buffers(xs,j,f,shift=0){let b=[[],[]];xs.forEach((x,i)=>b[xs[(i+shift)%xs.length].y].push(scores(f,x.k[j])));return b}
function pDiff(b,s){return (1+b[1].filter(v=>v<=s).length)/(1+b[1].length)-(1+b[0].filter(v=>v>=s).length)/(1+b[0].length)}
A(pDiff([[0,0],[0,0]],0)===0,"equal ties");A(pDiff([[-1,-1],[1,1]],-2)<0&&pDiff([[-1,-1],[1,1]],2)>0,"direction");
const train=cases.filter(x=>x.d<Date.UTC(2015,0,1)),cal=cases.filter(x=>x.d>=Date.UTC(2015,0,1)&&x.d<Date.UTC(2017,0,1)),test=cases.filter(x=>x.d>=Date.UTC(2017,0,1));A(train.at(-1).d<cal[0].d&&cal.at(-1).d<test[0].d,"split");
const models=names.map((_,j)=>fit(train,j)),ar=[];
for(let j=0;j<3;j++){let f=models[j],fixed=buffers(cal,j,f),on=fixed.map(a=>a.slice()),perm=buffers(cal,j,f,137);
let possible=Array.from({length:sizes[j]},(_,k)=>scores(f,k)).sort((a,b)=>a-b);
for(let b of [fixed,perm])for(let i=1;i<possible.length;i++)A(pDiff(b,possible[i])>=pDiff(b,possible[i-1])-1e-12,"monotone");
let ds=[[],[],[],[]],adds=0;
for(let x of test){A(on[0].length+on[1].length===cal.length+adds,"chronology");let z=scores(f,x.k[j]);ds[0].push(+(z>0));ds[1].push(+(pDiff(fixed,z)>0));ds[2].push(+(pDiff(on,z)>0));ds[3].push(+(pDiff(perm,z)>0));on[x.y].push(z);adds++}
ar.push(ds)}
function rng(seed){return()=>{seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return(seed>>>0)/4294967296}}
let windows=[];
for(let [lo,hi] of [[2017,2018],[2018,2019],[2019,2020],[2020,2022]]){let sel=test.map((x,i)=>x.d>=Date.UTC(lo,0,1)&&x.d<Date.UTC(hi,0,1)?i:-1).filter(i=>i>=0),y=sel.map(i=>test[i].y),ix=y.map((_,i)=>i),r=rng(20261227+lo);
function ba(v,ii){let n=[0,0],k=[0,0];for(let i of ii){n[y[i]]++;k[y[i]]+=v[i]}return(k[0]/n[0]+k[1]/n[1])/2}
let boots=Array.from({length:1000},()=>{let ii=[];while(ii.length<y.length){let k=Math.floor(r()*y.length);for(let z=0;z<30&&ii.length<y.length;z++)ii.push((k+z)%y.length)}return ii});
let results=[];for(let j=0;j<3;j++)for(let mode=0;mode<4;mode++){let ok=sel.map((k,i)=>+(ar[j][mode][k]===y[i]));
function cmp(b){let diff=ok.map((v,i)=>v-+(b[sel[i]]===y[i])),bt=boots.map(ii=>ba(diff,ii)).filter(Number.isFinite).sort((a,b)=>a-b);return {delta:ba(diff,ix),lower:bt[Math.floor(bt.length*.05)],flips:diff.filter(v=>v!==0).length,repairs:diff.filter(v=>v===1).length,harms:diff.filter(v=>v===-1).length}}
results.push({name:names[j]+"-"+["RAW","RANK-FIX","RANK-ONLINE","RANK-PERM"][mode],ba:ba(ok,ix),vsRaw:cmp(ar[j][0]),vsLast:cmp(ar[0][0])})}
windows.push({lo,hi,n:y.length,results,rankPairFlips:ar.map(ds=>[ds[1],ds[2],ds[3]].map((a,i)=>[ds[1],ds[2],ds[3]].slice(i+1).map(b=>sel.filter(k=>a[k]!==b[k]).length)))})}return {fixtures:"PASS",train:train.length,cal:cal.length,n:test.length,windows}
}
if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(run(require("fs").readFileSync(process.argv[2],"utf8")),null,2));
