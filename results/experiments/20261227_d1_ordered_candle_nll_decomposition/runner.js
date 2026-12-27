function run(raw){
const A=(x,m)=>{if(!x)throw Error(m)};
let h=0xcbf29ce484222325n;for(let i=0;i<raw.length;i++)h=((h^BigInt(raw.charCodeAt(i)))*0x100000001b3n)&0xffffffffffffffffn;A(h.toString(16)==="8bc16902c74ab2e0","hash");
const rows=raw.trimEnd().split("\n").slice(1).map(l=>{let a=l.split(",");return {d:Date.parse(a[0].replace(" ","T")),c:+a[4],h:+a[2],l:+a[3]}});A(rows.length===3653&&rows[0].d===Date.UTC(2012,0,1)&&rows.at(-1).d===Date.UTC(2021,11,31),"dates");A(rows.every((r,i)=>r.c>0&&(!i||r.d-rows[i-1].d===86400000)),"grid");

const B=Array.from({length:27},(_,i)=>[Math.floor(i/9),Math.floor(i/3)%3,i%3]),mask=B.map(x=>x[0]<=x[1]&&x[1]<=x[2]),sum=a=>a.reduce((s,v)=>s+v,0),norm=a=>{let s=sum(a);return a.map(v=>v/s)};A(mask.filter(Boolean).length===10,"legal");
function token(r,anchor){A(r.l<=r.c&&r.c<=r.h,"ohlc");let a=[r.l,r.c,r.h].map(v=>v<anchor?0:v===anchor?1:2),k=a[0]*9+a[1]*3+a[2];A(mask[k],"ordered");return k}
A(token({l:1,c:2,h:3},2)===5&&token({l:2,c:2,h:2},2)===13,"fixture equality");
let tok=rows.map((r,t)=>t?token(r,rows[t-1].c):-1),cases=[];for(let t=1;t<rows.length-1;t++)cases.push({x:tok[t],y:tok[t+1],d:rows[t+1].d});
const names=["PRODUCT-ROOT","MASK-ROOT","JOINT-ROOT","PRODUCT-CURRENT","MASK-CURRENT","JOINT-CURRENT"],windows=[];
function product(c){let m=Array.from({length:3},(_,j)=>norm(Array.from({length:3},(_,a)=>.5+c.reduce((s,v,k)=>s+(B[k][j]===a?v:0),0))));return B.map(w=>m[0][w[0]]*m[1][w[1]]*m[2][w[2]])}
const msk=p=>norm(p.map((v,k)=>mask[k]?v:0)),joint=c=>norm(c.map((v,k)=>v+(mask[k]?.5:0)));
for(const [lo,hi] of [[2015,2016],[2016,2017],[2017,2018],[2018,2019],[2019,2020],[2020,2022]]){let tr=cases.filter(x=>x.d<Date.UTC(lo,0,1)),te=cases.filter(x=>x.d>=Date.UTC(lo,0,1)&&x.d<Date.UTC(hi,0,1)),y=te.map(x=>+(B[x.y][1]===2)),prior=tr.filter(x=>B[x.y][1]===2).length/tr.length,root=Array(27).fill(0),table=Array.from({length:27},()=>Array(27).fill(0)),last=[0,1].map(()=>Array(2).fill(.5));
for(let x of tr){root[x.y]++;table[x.x][x.y]++;last[+(B[x.y][1]===2)][+(B[x.x][1]===2)]++}last=last.map(norm);
let rp=product(root),dists=table.map(c=>{let p=product(c),v=[rp,msk(rp),joint(root),p,msk(p),joint(c)];A(v.every(a=>Math.abs(sum(a)-1)<1e-12),"norm");for(let j of [1,2,4,5])A(v[j].every((v,k)=>mask[k]||v===0),"legal support");return v});
let pp=names.map((_,j)=>te.map(x=>dists[x.x][j])),base=te.map(x=>{let k=+(B[x.x][1]===2);return +(last[1][k]>last[0][k])}),dec=pp.map(a=>a.map(v=>+(sum(v.filter((_,k)=>B[k][1]===2))>prior))),ix=te.map((_,i)=>i),ba=(d,ix)=>{let n=[0,0],k=[0,0];for(let i of ix){n[y[i]]++;k[y[i]]+=d[i]}return(k[0]/n[0]+k[1]/n[1])/2};let seed=20261227+lo;function rng(){seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return(seed>>>0)/4294967296}let boots=Array.from({length:1000},()=>{let ix=[];while(ix.length<te.length){let j=Math.floor(rng()*te.length);for(let z=0;z<30&&ix.length<te.length;z++)ix.push((j+z)%te.length)}return ix});
function cmp(d,b){let delta=d.map((v,i)=>+(v===y[i])-+(b[i]===y[i])),bt=boots.map(ii=>ba(delta,ii)).filter(Number.isFinite).sort((a,b)=>a-b);return{delta:ba(delta,ix),lower:bt[Math.floor(bt.length*.05)],flips:d.filter((v,i)=>v!==b[i]).length,repairs:delta.filter(v=>v===1).length,harms:delta.filter(v=>v===-1).length}}
let result=names.map((name,j)=>{let a=pp[j],best=a.map(v=>v.indexOf(Math.max(...v)));return{name,top:best.filter((v,i)=>v===te[i].y).length/te.length,nll:-sum(a.map((v,i)=>Math.log(v[te[i].y])))/te.length,illegalMass:sum(a.map(v=>sum(v.filter((_,k)=>!mask[k]))))/te.length,illegalTop:best.filter(k=>!mask[k]).length,ba:ba(dec[j].map((v,i)=>+(v===y[i])),ix),vsLAST:cmp(dec[j],base)}});

let loss=pp.map(a=>a.map((v,i)=>{let joint=-Math.log(v[te[i].y]),p=sum(v.filter((_,k)=>+(B[k][1]===2)===y[i])),d=-Math.log(p),shape=-Math.log(v[te[i].y]/p);A(Math.abs(joint-d-shape)<1e-12,"chain rule");return [joint,d,shape]}));
let comps=[1,2,4,5].map(j=>{let b=j<3?0:3,delta=loss[j].map((x,i)=>x.map((v,k)=>loss[b][i][k]-v)),g=[0,1,2].map(k=>{let x=delta.map(v=>v[k]),mean=sum(x)/x.length,bt=boots.map(ii=>sum(ii.map(i=>x[i]))/ii.length).sort((a,b)=>a-b);return{mean,lower:bt[50]}});A(Math.abs(g[0].mean-g[1].mean-g[2].mean)<1e-12,"aggregate chain");return{arm:names[j],control:names[b],joint:g[0],direction:g[1],shape:g[2],shape_fraction:g[0].mean>0?g[2].mean/g[0].mean:null}});
windows.push({lo,hi,train:tr.length,test:te.length,LAST:ba(base.map((v,i)=>+(v===y[i])),ix),results:result,attribution:comps});}
return {fixtures:"PASS",data_fnv1a64:h.toString(16),legal:10,windows}
}
if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(run(require("fs").readFileSync(process.argv[2],"utf8")),null,2));