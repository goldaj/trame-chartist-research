function run(raw){
const A=(x,m)=>{if(!x)throw Error(m)};let h=0xcbf29ce484222325n;for(let i=0;i<raw.length;i++)h=((h^BigInt(raw.charCodeAt(i)))*0x100000001b3n)&0xffffffffffffffffn;A(h.toString(16)==="8bc16902c74ab2e0","hash");
const names=['LAST','COUNT8','NET','E','E+NET','AGE','E-LAG7','E-REVERSE','E-ROT','E-ABS'],sizes=[2,18,6,6,18,6,6,6,6,4],sum=a=>a.reduce((x,y)=>x+y,0);function rng(seed){return()=>{seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return(seed>>>0)/4294967296}}
const rows=raw.trimEnd().split("\n").slice(1).map(l=>{let a=l.split(",");return {d:Date.parse(a[0].replace(" ","T")),o:Math.round(Number(a[1])*100),h:Math.round(Number(a[2])*100),l:Math.round(Number(a[3])*100),c:Math.round(Number(a[4])*100),v:Number(a[5])}});
A(rows.length===3653&&rows[0].d===Date.UTC(2012,0,1)&&rows.at(-1).d===Date.UTC(2021,11,31),"dates");A(rows.every((r,i)=>[r.o,r.h,r.l,r.c].every(x=>Number.isSafeInteger(x)&&x>0)&&Number.isFinite(r.v)&&r.v>=0&&r.h>=r.l&&r.h>=Math.max(r.o,r.c)&&r.l<=Math.min(r.o,r.c)&&(!i||r.d-rows[i-1].d===86400000)),"grid");

function ex(z){let u=0,d=0,ui=0,uj=0,di=0,dj=0;let mi=0,ma=0;for(let j=1;j<z.length;j++){let a=z[j]-z[mi],b=z[ma]-z[j];if(a>u||(a===u&&a>0&&(mi<ui||(mi===ui&&j<uj)))){u=a;ui=mi;uj=j}if(b>d||(b===d&&b>0&&(ma<di||(ma===di&&j<dj)))){d=b;di=ma;dj=j}if(z[j]<z[mi])mi=j;if(z[j]>z[ma])ma=j}return{u,d,ui,uj,di,dj}}
function brute(z){let a={u:0,d:0,ui:0,uj:0,di:0,dj:0};for(let i=0;i<z.length;i++)for(let j=i+1;j<z.length;j++){let x=z[j]-z[i];if(x>a.u){a.u=x;a.ui=i;a.uj=j}if(-x>a.d){a.d=-x;a.di=i;a.dj=j}}return a}
const cmp=(a,b)=>a>b?2:a<b?0:1, e=z=>{let a=ex(z);return cmp(a.u,a.d)};
let fixtures=0;for(let k=0;k<3**9;k++){let z=Array.from({length:9},(_,i)=>Math.floor(k/3**i)%3);let a=ex(z),b=brute(z),rev=ex(z.slice().reverse());A(JSON.stringify(a)===JSON.stringify(b),"extrema");A(JSON.stringify(a)===JSON.stringify(ex(z.map(x=>x+100))),"translation");A(rev.u===a.d&&rev.d===a.u,"reverse");A(e(z.map(x=>-x))===2-e(z),"inverse");fixtures++}
function feat(rs,i){let sign=+(rs[i].c>rs[i-1].c),z=rs.slice(i-8,i+1).map(x=>x.c),bits=z.slice(1).map((x,j)=>+(x>z[j])),a=ex(z),t=cmp(a.u,a.d),net=cmp(z[8],z[0]),age=t===1?1:(t===2?a.uj:a.dj)>=5?2:0,lag=e(rs.slice(i-15,i-6).map(x=>x.c)),rot=e(z.slice(3).concat(z.slice(0,3))),abs=+(a.u+a.d>0&&2*Math.abs(a.u-a.d)>=a.u+a.d);return[sign,9*sign+sum(bits),3*sign+net,3*sign+t,9*sign+3*t+net,3*sign+age,3*sign+lag,3*sign+e(z.slice().reverse()),3*sign+rot,2*sign+abs]}
let cases=[],prefix=0;for(let i=32;i<rows.length-1;i++){let v=feat(rows,i);A(v.every((x,j)=>Number.isInteger(x)&&x>=0&&x<sizes[j]),"code");if(i%31===0){A(JSON.stringify(feat(rows.slice(0,i+1),i))===JSON.stringify(v),"prefix");prefix++}cases.push({d:rows[i+1].d,y:+(rows[i+1].c>rows[i].c),v})}
function bounds(c0,c1,n0,n1,k,B){let D=k*(c1*(n0+4)-c0*(n1+4))+4*(n0-n1),step=k*(n0+n1+8);return[D-step*Math.min(B,c1,n0-c0),D+step*Math.min(B,c0,n1-c1),D]}
let swapFixtures=0;
for(let n0=0;n0<=6;n0++)for(let n1=0;n1<=6;n1++)for(let c0=0;c0<=n0;c0++)for(let c1=0;c1<=n1;c1++)for(let k of [2,6,18])for(let B of [1,2]){
 let vals=new Set([c0]);
 for(let i=0;i<B;i++){let nxt=new Set(vals);for(let x of vals){let y=c1+c0-x;if(y>0&&n0>x)nxt.add(x+1);if(x>0&&n1>y)nxt.add(x-1)}vals=nxt}
 let ds=[...vals].map(x=>bounds(x,c1+c0-x,n0,n1,k,0)[2]),q=bounds(c0,c1,n0,n1,k,B),u=bounds(c1,c0,n1,n0,k,B);
 A(q[0]===Math.min(...ds)&&q[1]===Math.max(...ds),"exact swap bounds");A(q[0]===-u[1]&&q[1]===-u[0],"mirror");let r=bounds(c0,c1,n0,n1,k,B-1);A(q[0]<=r[0]&&q[1]>=r[1],"nest");swapFixtures++;
}
function fit(tr,j){let size=sizes[j],n=[0,0],c=Array.from({length:2},()=>Array(size).fill(0));for(let z of tr){n[z.y]++;c[z.y][z.v[j]]++}A(c.every((a,y)=>sum(a)===n[y]),"mass");let pred=c[0].map((x,k)=>{let a=4/size;return +((c[1][k]+a)/(n[1]+4)>(x+a)/(n[0]+4))});
let g=[1,2].map(B=>{let cert=c[0].map((x,k)=>{let [lo,hi,D]=bounds(x,c[1][k],n[0],n[1],size,B);A(pred[k]===+(D>0),"numerical");return (lo>0)===(hi>0)});let q=cert.filter(Boolean).length,ord=cert.map((_,k)=>k).sort((a,b)=>(c[0][b]+c[1][b])-(c[0][a]+c[1][a])||a-b),top=new Set(ord.slice(0,q));let sup=cert.map((_,k)=>top.has(k));A(sup.filter(Boolean).length===q,"matched count");return {cert,sup}});A(g[1].cert.every((x,k)=>!x||g[0].cert[k]),"mask nested");return {pred,g}}
let windows=[];for(let lo=2015;lo<=2020;lo++){const hi=lo===2020?2022:lo+1,bound=Date.UTC(lo-1,0,1),start=Date.UTC(lo,0,1),end=Date.UTC(hi,0,1),tr=cases.filter(x=>x.d<bound),cal=cases.filter(x=>x.d>=bound&&x.d<start),te=cases.filter(x=>x.d>=start&&x.d<end);A(tr.at(-1).d<cal[0].d&&cal.at(-1).d<te[0].d,"split");let fitters=names.map((_,j)=>fit(tr,j)),ta=fitters.map((f,j)=>te.map(z=>f.pred[z.v[j]])),ca=fitters.map((f,j)=>cal.map(z=>f.pred[z.v[j]])),yt=te.map(z=>z.y),n=yt.length,cls=[yt.filter(x=>x===0).length,yt.filter(x=>x===1).length],rd=rng(20261229+lo),ix=yt.map((_,i)=>i),boots=Array.from({length:1000},()=>{let ii=[];while(ii.length<n){let k=Math.floor(rd()*n);for(let j=0;j<30&&ii.length<n;j++)ii.push((k+j)%n)}let ns=[0,0],a=new Float64Array(n);for(let i of ii){a[i]++;ns[yt[i]]++}A(ns.every(x=>x>0),"nonexistent class");for(let i=0;i<n;i++)a[i]/=2*ns[yt[i]];return a});
let ba=v=>v.reduce((a,x,i)=>a+x/(2*cls[yt[i]]),0);
function compare(a,b){let dd=a.map((v,i)=>+(v===yt[i])- +(b[i]===yt[i])),pos=ix.filter(i=>dd[i]===1),neg=ix.filter(i=>dd[i]===-1);let bt=boots.map(w=>{let s=0;for(let i of pos)s+=w[i];for(let i of neg)s-=w[i];return s}).sort((a,b)=>a-b);return{delta:ba(dd),lower:bt[50],repairs:pos.length,harms:neg.length,flips:pos.length+neg.length,repairClasses:[0,1].map(y=>pos.filter(i=>yt[i]===y).length),harmClasses:[0,1].map(y=>neg.filter(i=>yt[i]===y).length)}}
let results=ta.map((a,j)=>({name:names[j],ba:ba(a.map((x,i)=>+(x===yt[i]))),vsLAST:compare(a,ta[0])})),routers=[];
for(let j=1;j<names.length;j++){
 let f=fitters[j],g=f.g,lag=te.map((z,i)=>i>=7?te[i-7].v[j]:cal[cal.length+i-7].v[j]),ds=[],diag=[],ns=[];
 for(let k=0;k<2;k++){
  let masks=[te.map(z=>g[k].cert[z.v[j]]),te.map(z=>g[k].sup[z.v[j]]),lag.map(x=>g[k].cert[x]),te.map(z=>!g[k].cert[z.v[j]])];
  for(let m of masks){ds.push(ta[0].map((v,i)=>m[i]?ta[j][i]:v))}
  diag.push({certStates:g[k].cert.filter(Boolean).length,supportMaskDiff:g[k].cert.filter((x,i)=>x!==g[k].sup[i]).length,active:masks.map(m=>m.filter((v,i)=>v&&ta[0][i]!==ta[j][i]).length),codesDiff:masks[0].filter((x,i)=>x!==masks[1][i]).length})
  ns.push(...['CERT','SUPPORT','LAG','INVERSE'].map(x=>x+(k+1)));
 }
 let scores=ds.map((a,k)=>({name:ns[k],ba:ba(a.map((x,i)=>+(x===yt[i]))),vsLAST:compare(a,ta[0]),vsDONOR:compare(a,ta[j]),vsSUPPORT:compare(a,ds[Math.floor(k/4)*4+1]),vsLAG:compare(a,ds[Math.floor(k/4)*4+2]),vsINVERSE:compare(a,ds[Math.floor(k/4)*4+3])}));
 routers.push({donor:names[j],diag,scores})
}
windows.push({lo,hi,n,train:tr.length,cal:cal.length,cls,results,routers})}return{fixtures,swapFixtures,prefix,windows}}
if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(run(require("fs").readFileSync(process.argv[2],"utf8")),null,2));