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
const order=[6,5,4,3,2,1,0,7,8,9,10];
function build(xs,n,fallback,depth=0){let pred=choose(xs,n,fallback),node={pred,depth};if(depth===order.length)return node;let f=order[depth],a=xs.filter(x=>!x.x[f]),b=xs.filter(x=>x.x[f]);if(Math.min(a.length,b.length)<10)return node;node.f=f;node.children=[build(a,n,pred,depth+1),build(b,n,pred,depth+1)];return node}
function pred(t,x){while(t.children)t=t.children[x.x[t.f]];return t.pred}
function leaves(t){return t.children?sum(t.children.map(leaves)):1}
function shape(t){return t.children?[t.f,...t.children.map(shape)]:0}
function prune(t,b){if(!t.children)return {...t};let ss=[b.filter(x=>!x.x[t.f]),b.filter(x=>x.x[t.f])],node={...t,children:t.children.map((v,i)=>prune(v,ss[i]))};let n=N(b),g=[0,0];for(let z of b)g[z.y]+= +(pred(node,z)===z.y)- +(t.pred===z.y);if(n[0]>=5&&n[1]>=5&&Math.min(...g)>=0&&sum(g)>0)return node;return {pred:t.pred,depth:t.depth}}
function refit(t,xs,n,fallback){let q={...t,pred:choose(xs,n,fallback)};if(t.children){let a=[xs.filter(x=>!x.x[t.f]),xs.filter(x=>x.x[t.f])];q.children=t.children.map((c,i)=>refit(c,a[i],n,q.pred))}return q}
function forest(xs){let n=N(xs);return [0,1].map(l=>build(xs.filter(x=>x.l===l),n,0))}
function lastfit(xs){let n=N(xs);return [0,1].map(l=>choose(xs.filter(x=>x.l===l),n,0))}

function truncate(t,d){if(!t.children||t.depth>=d)return {pred:t.pred,depth:t.depth};return {...t,children:t.children.map(c=>truncate(c,d))}}
function score(v,y,ix){let n=[0,0],k=[0,0];for(let i of ix){n[y[i]]++; k[y[i]]+=v[i]}return (k[0]/n[0]+k[1]/n[1])/2}
function compare(dec,base,y,seed,alpha=.05){let diff=dec.map((v,i)=>+(v===y[i])- +(base[i]===y[i])),ix=y.map((_,i)=>i),r=rng(seed),bs=[];for(let b=0;b<1000;b++){let ii=[];while(ii.length<y.length){let k=Math.floor(r()*y.length);for(let z=0;z<30&&ii.length<y.length;z++)ii.push((k+z)%y.length)}let p=score(diff,y,ii);if(Number.isFinite(p))bs.push(p)}bs.sort((a,b)=>a-b);return {ba_delta:score(diff,y,ix),raw_delta:sum(diff)/y.length,lower:bs[Math.floor(bs.length*alpha)],repairs:[0,1].map(k=>diff.filter((v,i)=>v===1&&y[i]===k).length),harms:[0,1].map(k=>diff.filter((v,i)=>v===-1&&y[i]===k).length),flips:diff.filter(x=>x!==0).length}}
let fix=0;for(let k=0;k<256;k++){let x={x:Array.from({length:11},(_,i)=>(k>>i)&1)},t={pred:0,depth:0,f:0,children:[{pred:1,depth:1},{pred:0,depth:1}]};A(pred(truncate(t,0),x)===0,"root");A(pred(truncate(t,1),x)===pred(t,x),"depth");fix+=2}
let ysynt=Array.from({length:240},(_,i)=>i%2),zero=ysynt.map(()=>0),positive=ysynt.slice(),bad=ysynt.map(y=>1-y);
let p=compare(positive,zero,ysynt,42,.0125),b=compare(bad,zero,ysynt,42,.0125),eq=compare(zero,zero,ysynt,42,.0125);A(p.lower>0&&p.raw_delta>0&&b.lower<0&&eq.lower===0,"gate fixtures");fix+=3;
let out=[],depths=[1,2,4,8];
for(let lo of [2015,2016,2017,2018,2019,2020]){
 let hi=lo===2020?2022:lo+1,tr=cases.filter(x=>x.d<Date.UTC(lo,0,1)),te=cases.filter(x=>x.d>=Date.UTC(lo,0,1)&&x.d<Date.UTC(hi,0,1)),split=Math.floor(tr.length*2/3),A0=tr.slice(0,split),B0=tr.slice(split),lf=lastfit(tr),la=lastfit(A0),n=N(tr),full=forest(tr),fa=forest(A0),tt=depths.map(d=>fa.map(t=>truncate(t,d))),yt=B0.map(z=>z.y),bt=B0.map(z=>la[z.l]);
 let cal=tt.map((f,i)=>({depth:depths[i],leaves:sum(f.map(leaves)),...compare(B0.map(z=>pred(f[z.l],z)),bt,yt,20261228+lo,.0125)}));
 let valid=cal.filter(x=>x.lower>0&&x.raw_delta>=0).sort((a,b)=>b.ba_delta-a.ba_delta||a.depth-b.depth),d=valid[0]?.depth??0;let sel=fa.map(t=>truncate(t,d)),rf=sel.map((t,l)=>refit(t,tr.filter(x=>x.l===l),n,0));A(JSON.stringify(sel.map(shape))===JSON.stringify(rf.map(shape)),"structure");
 let names=["LAST-FULL","LAST-A","FULL-PREFIX","A-PREFIX",...depths.map(d=>"A-DEPTH"+d),"A-SELECTED","REFIT-SELECTED"],dec=[te.map(z=>lf[z.l]),te.map(z=>la[z.l]),...[full,fa,...tt,sel,rf].map(f=>te.map(z=>pred(f[z.l],z)))],y=te.map(x=>x.y),ix=y.map((_,i)=>i);
 let results=names.map((name,j)=>{let ok=dec[j].map((v,i)=>+(v===y[i]));return {name,ba:score(ok,y,ix),raw:sum(ok)/ok.length,vsLAST:compare(dec[j],dec[0],y,20261228+lo),vsA:compare(dec[j],dec[1],y,20261228+lo)}});
 out.push({lo,hi,train:tr.length,A:A0.length,B:B0.length,n:y.length,classes:N(te),B_class:N(B0),selected_depth:d,cal,results})
}return {fixtures:fix,windows:out}}
if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(run(require("fs").readFileSync(process.argv[2],"utf8")),null,2));
