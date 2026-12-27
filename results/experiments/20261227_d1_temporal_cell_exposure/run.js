function run(raw){
const A=(x,m)=>{if(!x)throw Error(m)};
let h=0xcbf29ce484222325n;for(let i=0;i<raw.length;i++)h=((h^BigInt(raw.charCodeAt(i)))*0x100000001b3n)&0xffffffffffffffffn;A(h.toString(16)==="8bc16902c74ab2e0","hash");
const rows=raw.trimEnd().split("\n").slice(1).map(l=>{let a=l.split(",");return {d:Date.parse(a[0].replace(" ","T")),c:+a[4]}});A(rows.length===3653&&rows[0].d===Date.UTC(2012,0,1)&&rows.at(-1).d===Date.UTC(2021,11,31),"dates");A(rows.every((r,i)=>r.c>0&&(!i||r.d-rows[i-1].d===86400000)),"grid");
const s=rows.slice(1).map((r,i)=>+(r.c>rows[i].c));
const cases=[];for(let t=7;t<s.length-1;t++){let w=s.slice(t-7,t+1);cases.push({k:[w[7],w.reduce((a,b)=>a+b,0),w.reduce((a,b)=>a*2+b,0)],y:s[t+1],d:rows[t+2].d,block:Math.floor(rows[t+1].d/(30*86400000))})}
function rng(seed){return()=>{seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return(seed>>>0)/4294967296}}
const sizes=[2,9,256],grammars=["LAST","BAG","WORD"],sum=a=>a.reduce((a,b)=>a+b,0);
function weights(xs,j,mode,seed){
 let out=xs.map(()=>1),n=[0,0],groups=new Map();
 for(let x of xs){n[x.y]++;let k=x.y+":"+x.k[j]+":"+x.block;groups.set(k,(groups.get(k)||0)+1)}
 if(mode){out=xs.map(x=>1/groups.get(x.y+":"+x.k[j]+":"+x.block));let mass=[0,0];xs.forEach((x,i)=>mass[x.y]+=out[i]);out=out.map((w,i)=>w*n[xs[i].y]/mass[xs[i].y]);if(mode===2)for(let y of [0,1]){let ix=xs.map((x,i)=>x.y===y?i:-1).filter(i=>i>=0),r=rng(seed+y);for(let a=ix.length-1;a>0;a--){let b=Math.floor(r()*(a+1));[out[ix[a]],out[ix[b]]]=[out[ix[b]],out[ix[a]]]}}}
 let check=[0,0];xs.forEach((x,i)=>check[x.y]+=out[i]);A(check.every((v,i)=>Math.abs(v-n[i])<1e-8)&&out.every(w=>w>0),"mass");return {out,groups:groups.size};
}
let dummy=Array.from({length:8},(_,i)=>({k:[i%2,i,i],y:i%2,block:i}));for(let j of [0,1,2])A(weights(dummy,j,1,7).out.every(v=>v===1),"singleton");
function fit(xs,j,mode,seed){let {out,groups}=weights(xs,j,mode,seed),f=[0,1].map(()=>Array(sizes[j]).fill(.5));xs.forEach((x,i)=>f[x.y][x.k[j]]+=out[i]);f=f.map(a=>{let z=sum(a);return a.map(v=>v/z)});return {f,groups,effective:sum(out)**2/sum(out.map(w=>w*w))}}
let windows=[];
for(const [lo,hi] of [[2015,2016],[2016,2017],[2017,2018],[2018,2019],[2019,2020],[2020,2022]]){
let tr=cases.filter(x=>x.d<Date.UTC(lo,0,1)),te=cases.filter(x=>x.d>=Date.UTC(lo,0,1)&&x.d<Date.UTC(hi,0,1));A(tr.at(-1).d<te[0].d&&te.length>=365,"split");
let models=[];for(let j=0;j<3;j++)for(let mode=0;mode<3;mode++){let {f,groups,effective}=fit(tr,j,mode,20261227+lo+17*j);let dec=te.map(x=>+(f[1][x.k[j]]>f[0][x.k[j]]));models.push({name:grammars[j]+"-"+["UNIFORM","EXPOSURE","PERM"][mode],groups,effective,dec})}
let y=te.map(x=>x.y),ix=te.map((_,i)=>i),r=rng(20261227+lo);
function ba(v,ii){let n=[0,0],k=[0,0];for(let i of ii){n[y[i]]++;k[y[i]]+=v[i]}return(k[0]/n[0]+k[1]/n[1])/2}
let boots=Array.from({length:1000},()=>{let ii=[];while(ii.length<te.length){let k=Math.floor(r()*te.length);for(let z=0;z<30&&ii.length<te.length;z++)ii.push((k+z)%te.length)}return ii});
let results=models.map((m,j)=>{let ok=m.dec.map((v,i)=>+(v===y[i]));function cmp(b){let delta=ok.map((v,i)=>v-+(b.dec[i]===y[i])),bt=boots.map(ii=>ba(delta,ii)).filter(Number.isFinite).sort((a,b)=>a-b);return {delta:ba(delta,ix),lower:bt[Math.floor(bt.length*.05)],flips:delta.filter(v=>v!==0).length,repairs:delta.filter(v=>v===1).length,harms:delta.filter(v=>v===-1).length}}
return {name:m.name,groups:m.groups,effective:m.effective,ba:ba(ok,ix),vsLast:cmp(models[0]),vsOwn:cmp(models[Math.floor(j/3)*3])}})
windows.push({lo,hi,train:tr.length,test:te.length,results})}return {fixtures:"PASS",data_fnv1a64:h.toString(16),windows}}
if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(run(require("fs").readFileSync(process.argv[2],"utf8")),null,2));
