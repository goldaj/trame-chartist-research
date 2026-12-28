function run(raw){
const A=(x,m)=>{if(!x)throw Error(m)};let h=0xcbf29ce484222325n;for(let i=0;i<raw.length;i++)h=((h^BigInt(raw.charCodeAt(i)))*0x100000001b3n)&0xffffffffffffffffn;A(h.toString(16)==="8bc16902c74ab2e0","hash");
const rows=raw.trimEnd().split("\n").slice(1).map(l=>{let a=l.split(",");return {d:Date.parse(a[0].replace(" ","T")),o:+a[1],h:+a[2],l:+a[3],c:+a[4],v:+a[5]}});A(rows.length===3653&&rows[0].d===Date.UTC(2012,0,1)&&rows.at(-1).d===Date.UTC(2021,11,31),"dates");A(rows.every((r,i)=>Number.isFinite(r.v)&&r.v>=0&&r.l>0&&r.l<=Math.min(r.o,r.c)&&Math.max(r.o,r.c)<=r.h&&(!i||r.d-rows[i-1].d===86400000)),"grid");

const sum=a=>a.reduce((x,y)=>x+y,0);function rng(seed){return()=>{seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return(seed>>>0)/4294967296}}

function med(a){let b=a.slice().sort((x,y)=>x-y);return (b[(b.length-1)>>1]+b[b.length>>1])/2}
const rr=rows.map((r,i)=>i?Math.log(r.c/rows[i-1].c):0),vol=rows.map(r=>r.v),rg=rows.map(r=>Math.log(r.h/r.l)),abs=rr.map(Math.abs),sign=rows.map((r,i)=>i?+(r.c>rows[i-1].c):0);
let cases=[];
for(let t=33;t<rows.length-1;t++){
 let a=+(abs[t]>med(abs.slice(t-32,t))),v=+(vol[t]>med(vol.slice(t-32,t))),g=+(rg[t]>med(rg.slice(t-32,t))),p=+(rows[t].c>(rows[t].h+rows[t].l)/2),word=sign.slice(t-7,t).reduce((s,z)=>2*s+z,0);
 let l=sign[t],y=sign[t+1],x=[...sign.slice(t-7,t),a,v,g,p];
 cases.push({d:rows[t+1].d,x,l,y,k:(2*word+l)*16+8*a+4*v+2*g+p})
}

function N(xs){return [xs.filter(x=>x.y===0).length,xs.filter(x=>x.y===1).length]}
function choose(xs,n,fallback){let c=N(xs),d=c[1]*n[0]-c[0]*n[1];return d===0?fallback:+(d>0)}

function vec(z,rich){let v=[1,2*z.l-1,...(rich?z.x.map(a=>2*a-1):[])],q=Math.sqrt(v.length);return v.map(x=>x/q)}
function dot(a,b){return sum(a.map((x,i)=>x*b[i]))}
function init(d){return {w:Array(d).fill(0),avg:Array(d).fill(0),n:0,updates:0}}
function step(st,x,y,cap){let yy=2*y-1,margin=yy*dot(st.w,x),loss=Math.max(0,1-margin),tau=Math.min(cap,loss/dot(x,x));if(tau>0){for(let j=0;j<x.length;j++)st.w[j]+=tau*yy*x[j];st.updates++}
st.n++;for(let j=0;j<x.length;j++)st.avg[j]+=(st.w[j]-st.avg[j])/st.n;return tau}
function dec(st,x,avg){return +(dot(avg?st.avg:st.w,x)>0)}
let fixtures=0;for(let yy of [0,1])for(let cap of [.01,.05,.5,2])for(let x of [[1,0],[0,2],[1,1],[-1,1]]){let st=init(2),n=dot(x,x),t=step(st,x,yy,cap);A(Math.abs(t-Math.min(cap,1/n))<1e-12,"step");A(Math.abs(dot(st.w,x)*(2*yy-1)-t*n)<1e-12,"margin");fixtures++}
const names=["LAST-FULL","PA-LAST-FROZEN","PA-LAST-ONLINE","PA-RICH-FROZEN","PA-RICH-ONLINE","AVG-RICH-FROZEN","AVG-RICH-ONLINE","PA-RICH-DELAY"];
let out=[];for(let lo of [2015,2016,2017,2018,2019,2020]){
 let hi=lo===2020?2022:lo+1,tr=cases.filter(x=>x.d<Date.UTC(lo,0,1)),te=cases.filter(x=>x.d>=Date.UTC(lo,0,1)&&x.d<Date.UTC(hi,0,1)),n=N(tr),caps=n.map(v=>.05*tr.length/(2*v)),lf=[0,1].map(l=>choose(tr.filter(x=>x.l===l),n,0));
 let small=init(2),rich=init(13);for(let z of tr){step(small,vec(z,false),z.y,caps[z.y]);step(rich,vec(z,true),z.y,caps[z.y])}
 const clone=x=>JSON.parse(JSON.stringify(x));let so=clone(small),ro=clone(rich),ao=clone(rich),dl=clone(rich),preds=names.map(()=>[]),pending=null;
 for(let z of te){let a=vec(z,false),b=vec(z,true),v=[lf[z.l],dec(small,a,false),dec(so,a,false),dec(rich,b,false),dec(ro,b,false),dec(rich,b,true),dec(ao,b,true),dec(dl,b,false)];v.forEach((p,i)=>preds[i].push(p));
    step(so,a,z.y,caps[z.y]);step(ro,b,z.y,caps[z.y]);step(ao,b,z.y,caps[z.y]);if(pending)step(dl,pending.x,pending.y,caps[pending.y]);pending={x:b,y:z.y};
 }
 let y=te.map(z=>z.y),ix=y.map((_,i)=>i),r=rng(20261228+lo);
 function ba(v,ii){let n=[0,0],k=[0,0];for(let i of ii){n[y[i]]++;k[y[i]]+=v[i]}return(k[0]/n[0]+k[1]/n[1])/2}
 let boots=Array.from({length:1000},()=>{let ii=[];while(ii.length<y.length){let k=Math.floor(r()*y.length);for(let z=0;z<30&&ii.length<y.length;z++)ii.push((k+z)%y.length)}return ii});
 let results=names.map((name,j)=>{let ok=preds[j].map((v,i)=>+(v===y[i]));function cmp(b){let diff=ok.map((v,i)=>v-+(preds[b][i]===y[i])),bt=boots.map(ii=>ba(diff,ii)).filter(Number.isFinite).sort((a,b)=>a-b);return {delta:ba(diff,ix),raw_delta:sum(diff)/diff.length,lower:bt[Math.floor(bt.length*.05)],repairs:[0,1].map(k=>diff.filter((v,i)=>v===1&&y[i]===k).length),harms:[0,1].map(k=>diff.filter((v,i)=>v===-1&&y[i]===k).length),flips:preds[j].filter((v,i)=>v!==preds[b][i]).length}}return {name,ba:ba(ok,ix),raw:sum(ok)/ok.length,vsLAST:cmp(0),vsFrozenRich:cmp(3),vsFrozenAvg:cmp(5),vsFrozenLast:cmp(1)}});
 out.push({lo,hi,train:tr.length,n:y.length,classes:N(te),updates:{small_train:small.updates,rich_train:rich.updates,small_online:so.updates-small.updates,rich_online:ro.updates-rich.updates,average_online:ao.updates-rich.updates,delay_online:dl.updates-rich.updates},results})
}return {fixtures,windows:out}}
if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(run(require("fs").readFileSync(process.argv[2],"utf8")),null,2));
