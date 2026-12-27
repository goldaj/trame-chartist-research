function run(raw){
const A=(x,m)=>{if(!x)throw Error(m)};
let h=0xcbf29ce484222325n;for(let i=0;i<raw.length;i++)h=((h^BigInt(raw.charCodeAt(i)))*0x100000001b3n)&0xffffffffffffffffn;A(h.toString(16)==="8bc16902c74ab2e0","hash");
const rows=raw.trimEnd().split("\n").slice(1).map(l=>{let a=l.split(",");return {d:Date.parse(a[0].replace(" ","T")),c:+a[4],v:+a[5]}});A(rows.length===3653&&rows[0].d===Date.UTC(2012,0,1)&&rows.at(-1).d===Date.UTC(2021,11,31),"dates");A(rows.every((r,i)=>r.c>0&&(!i||r.d-rows[i-1].d===86400000)),"grid");

const med=a=>{let b=a.slice().sort((x,y)=>x-y);return (b[14]+b[15])/2},sum=a=>a.reduce((s,v)=>s+v,0);
let ret=rows.map((x,t)=>t?Math.log(x.c/rows[t-1].c):0);
function ctx(t){A(t>=31,"history");return 4*+(ret[t]>0)+2*+(Math.abs(ret[t])>=med(ret.slice(t-30,t).map(Math.abs)))+ +(rows[t].v>=med(rows.slice(t-30,t).map(x=>x.v)))}
let z=rows.map((_,t)=>t>=31?ctx(t):-1),cases=[];for(let t=485;t<rows.length-1;t++)cases.push({t,z:z[t],y:+(ret[t+1]>0),d:rows[t+1].d});
function density(t,m){let a=Array(m).fill(.5);A(t-89>=31&&t<rows.length,"density time");for(let j=t-89;j<=t;j++)a[m===4?z[j]%4:z[j]]++;return a.map(v=>v/sum(a))}
A(density(485-365,8).length===8,"lag");
function pw(c,w,k,full=false){let s=0,n=0;for(let j=0;j<8;j++)if(full?j===k:(j>>2)===k){s+=w[j]*c[j][1];n+=w[j]*sum(c[j])}return s/n}
let fixture=Array.from({length:8},(_,j)=>[j+1,j+2]);for(let j=0;j<8;j++)A(Math.abs(pw(fixture,Array.from({length:8},(_,k)=>.1+k*.17),j,true)-pw(fixture,Array(8).fill(1),j,true))<1e-12,"ratio cancellation");
const names=["LAST","FULL","LAST-RATIO4","LAST-RATIO8","LAST-RATIO8-PRIOR","FULL-RATIO8","LAST-RATIO8-LAG365","LAST-RATIO8-FROZEN"];
let windows=[];
for(const [lo,hi] of [[2015,2016],[2016,2017],[2017,2018],[2018,2019],[2019,2020],[2020,2022]]){let tr=cases.filter(x=>x.d<Date.UTC(lo,0,1)),te=cases.filter(x=>x.d>=Date.UTC(lo,0,1)&&x.d<Date.UTC(hi,0,1)),y=te.map(x=>x.y),c=Array.from({length:8},()=>[0,0]);for(let x of tr)c[x.z][x.y]++;A(c.every(a=>sum(a)>0),"full support");let n8=c.map(a=>sum(a)+.5),n4=Array.from({length:4},(_,j)=>sum(c[j])+sum(c[j+4])+.5),n=sum(c.map(sum)),prior=sum(c.map(a=>a[1]))/n;
let ratio=(t,m)=>{let b=density(t,m),a=m===4?n4:n8;return Array.from({length:8},(_,j)=>b[j%m]/(a[j%m]/sum(a)))};let one=Array(8).fill(1),fixed=ratio(te[0].t,8),ess=[];
let preds=te.map(x=>{let s=x.z>>2,a=ratio(x.t,4),b=ratio(x.t,8),l=ratio(x.t-365,8),wp=sum(c.map((v,j)=>v[1]*b[j]))/sum(c.map((v,j)=>sum(v)*b[j]));let eff=b=>sum(c.map((v,j)=>sum(v)*b[j]))**2/sum(c.map((v,j)=>sum(v)*b[j]**2));ess.push([eff(a),eff(b),eff(l),eff(fixed)]);let f=pw(c,one,x.z,true),g=pw(c,b,x.z,true);A(Math.abs(f-g)<1e-12,"cancel");return [+(pw(c,one,s)>prior),+(f>prior),+(pw(c,a,s)>prior),+(pw(c,b,s)>prior),+(pw(c,b,s)>wp),+(Math.abs(g-prior)<1e-12?f>prior:g>prior),+(pw(c,l,s)>prior),+(pw(c,fixed,s)>prior)]});
let dec=names.map((_,j)=>preds.map(x=>x[j]));A(dec[1].join()===dec[5].join(),"invariance");let ix=te.map((_,i)=>i),ba=(d,ix)=>{let n=[0,0],k=[0,0];for(let i of ix){n[y[i]]++;k[y[i]]+=d[i]}return(k[0]/n[0]+k[1]/n[1])/2};let seed=20261227+lo;function rng(){seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return(seed>>>0)/4294967296}let boots=Array.from({length:1000},()=>{let ix=[];while(ix.length<te.length){let j=Math.floor(rng()*te.length);for(let z=0;z<30&&ix.length<te.length;z++)ix.push((j+z)%te.length)}return ix});
function cmp(d,b){let delta=d.map((v,i)=>+(v===y[i])-+(b[i]===y[i])),bt=boots.map(ii=>ba(delta,ii)).filter(Number.isFinite).sort((a,b)=>a-b);return{delta:ba(delta,ix),lower:bt[Math.floor(bt.length*.05)],flips:d.filter((v,i)=>v!==b[i]).length,repairs:delta.filter(v=>v===1).length,harms:delta.filter(v=>v===-1).length}}
let results=dec.map((d,j)=>({name:names[j],ba:ba(d.map((v,i)=>+(v===y[i])),ix),vsLAST:cmp(d,dec[0])}));windows.push({lo,hi,train:tr.length,test:te.length,effective:[0,1,2,3].map(j=>({mean:sum(ess.map(x=>x[j]))/ess.length,min:Math.min(...ess.map(x=>x[j]))})),results});}
return {fixtures:"PASS",data_fnv1a64:h.toString(16),windows}
}
if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(run(require("fs").readFileSync(process.argv[2],"utf8")),null,2));