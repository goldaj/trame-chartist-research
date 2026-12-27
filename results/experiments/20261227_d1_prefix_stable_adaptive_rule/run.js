function run(raw){
const A=(x,m)=>{if(!x)throw Error(m)};
let h=0xcbf29ce484222325n;for(let i=0;i<raw.length;i++)h=((h^BigInt(raw.charCodeAt(i)))*0x100000001b3n)&0xffffffffffffffffn;A(h.toString(16)==="8bc16902c74ab2e0","hash");
const rows=raw.trimEnd().split("\n").slice(1).map(l=>{let a=l.split(",");return {d:Date.parse(a[0].replace(" ","T")),c:+a[4]}});A(rows.length===3653&&rows[0].d===Date.UTC(2012,0,1)&&rows.at(-1).d===Date.UTC(2021,11,31),"dates");A(rows.every((r,i)=>r.c>0&&(!i||r.d-rows[i-1].d===86400000)),"grid");
const s=rows.slice(1).map((r,i)=>+(r.c>rows[i].c));
function states(bits,mode){let a=0,L=0,r=0,prev=-1,closed=0,out=[],words=[];for(let t=0;t<bits.length;t++){let q=bits[t],before=r;a++;let hit=mode===0?a===2:mode===1?a===4:a===4||(a>=2&&(r===0?prev===q:prev!==q));if(hit){L=a;words.push(bits.slice(t-a+1,t+1));a=0;r=mode===3?1-q:q;closed=t+1}else A(r===before,"rule fixed");A(a>=0&&a<4&&L<=4,"state");out.push({q,a,L,r,hit:+hit});prev=q}A(words.flat().join("")===bits.slice(0,closed).join(""),"reconstruct");return out}
let fixtures=0;for(let n=0;n<=8;n++)for(let x=0;x<2**n;x++){let b=n?x.toString(2).padStart(n,"0").split("").map(Number):[];for(let m=0;m<4;m++){let f=states(b,m);for(let t=0;t<=n;t++){A(JSON.stringify(states(b.slice(0,t),m))===JSON.stringify(f.slice(0,t)),"prefix");fixtures++}}}
let st=[0,1,2,3].map(m=>states(s,m)),key=x=>((2*x.q+x.r)*4+x.a)*5+x.L,dk=x=>(x.q*4+x.a)*5+x.L;
const cases=[];for(let t=7;t<s.length-1;t++){let [f2,f4,d,sw]=st.map(a=>a[t]);cases.push({key:[s[t],key(f2),key(f4),key(d),4*d.q+d.a,dk(d),key(sw)],hits:[f2.hit,f4.hit,d.hit,sw.hit],age:d.a,y:s[t+1],d:rows[t+2].d})}
const names=["LAST","FIX2-STATE","FIX4-STATE","DYN-STATE","DYN-AGE","DYN-LENGTH","SWAP-STATE"],sizes=[2,80,80,80,8,40,80],sum=a=>a.reduce((a,b)=>a+b,0);
function fit(xs,j){let counts=[0,1].map(()=>Array(sizes[j]).fill(.5));for(const x of xs){A(x.key[j]>=0&&x.key[j]<sizes[j],"alphabet");counts[x.y][x.key[j]]++}return counts.map(a=>{let z=sum(a);return a.map(v=>v/z)})}
function rng(seed){return()=>{seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return(seed>>>0)/4294967296}}
let windows=[];
for(const [lo,hi] of [[2015,2016],[2016,2017],[2017,2018],[2018,2019],[2019,2020],[2020,2022]]){
let tr=cases.filter(x=>x.d<Date.UTC(lo,0,1)),te=cases.filter(x=>x.d>=Date.UTC(lo,0,1)&&x.d<Date.UTC(hi,0,1));A(tr.at(-1).d<te[0].d&&te.length>=365,"split");
let dec=names.map((_,j)=>{let f=fit(tr,j);return te.map(x=>+(f[1][x.key[j]]>f[0][x.key[j]]))});
let y=te.map(x=>x.y),ix=te.map((_,i)=>i),r=rng(20261227+lo);
function ba(v,ii){let n=[0,0],k=[0,0];for(let i of ii){n[y[i]]++;k[y[i]]+=v[i]}return(k[0]/n[0]+k[1]/n[1])/2}
let boots=Array.from({length:1000},()=>{let ii=[];while(ii.length<te.length){let k=Math.floor(r()*te.length);for(let z=0;z<30&&ii.length<te.length;z++)ii.push((k+z)%te.length)}return ii});
let results=names.map((name,j)=>{let ok=dec[j].map((v,i)=>+(v===y[i]));function cmp(b){let delta=ok.map((v,i)=>v-+(dec[b][i]===y[i])),bt=boots.map(ii=>ba(delta,ii)).filter(Number.isFinite).sort((a,b)=>a-b);return {delta:ba(delta,ix),lower:bt[Math.floor(bt.length*.05)],flips:delta.filter(v=>v!==0).length,repairs:delta.filter(v=>v===1).length,harms:delta.filter(v=>v===-1).length}}
return {name,ba:ba(ok,ix),occupiedTrain:new Set(tr.map(x=>x.key[j])).size,vsLast:cmp(0),vsAge:cmp(4)}})
windows.push({lo,hi,train:tr.length,test:te.length,boundaries:[0,1,2,3].map(j=>te.filter(x=>x.hits[j]).length),diffBoundaries:[0,1,3].map(j=>te.filter(x=>x.hits[j]!==x.hits[2]).length),age:[0,1,2,3].map(a=>te.filter(x=>x.age===a).length),results})}
return {fixtures:"PASS",fixtureCount:fixtures,data_fnv1a64:h.toString(16),windows}}
if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(run(require("fs").readFileSync(process.argv[2],"utf8")),null,2));
