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
let fix=0;
function make(y,b,n){return Array.from({length:n},()=>({y,l:0,x:Array.from({length:11},(_,i)=>i===6?b:0)}))}
let A0=[...make(0,0,15),...make(1,0,5),...make(0,1,5),...make(1,1,15)];let a=build(A0,[20,20],0),saved=JSON.stringify(a);let b1=[...make(0,0,10),...make(1,1,10)],b2=[...make(0,1,10),...make(1,0,10)],b3=[...make(0,0,5),...make(1,0,5)],b4=[...make(0,0,10),...make(1,1,4)];
let p1=prune(a,b1),p2=prune(a,b2),p3=prune(a,b3),p4=prune(a,b4);if(leaves(p1)!==2||leaves(p2)!==1||leaves(p3)!==1||leaves(p4)!==1||JSON.stringify(a)!==saved)throw Error("fixture");
if(JSON.stringify(shape(refit(p1,A0.concat(b2),N(A0.concat(b2)),0)))!==JSON.stringify(shape(p1)))throw Error("refit");fix+=5;
for(let a=0;a<5;a++)for(let b=0;b<5;b++)for(let n0=1;n0<=5;n0++)for(let n1=1;n1<=5;n1++){let xs=[...make(0,0,a),...make(1,0,b)],c=choose(xs,[n0,n1],0);if(c===1?b*n0<a*n1:b*n0>a*n1)throw Error("choice");fix++}
let out=[],names=["LAST-FULL","LAST-A","LAST-B","LOOKUP-FULL","FULL-PREFIX","A-PREFIX","A-PRUNED","REFIT-PRUNED"];
for(let lo of [2015,2016,2017,2018,2019,2020]){
 let hi=lo===2020?2022:lo+1,tr=cases.filter(x=>x.d<Date.UTC(lo,0,1)),te=cases.filter(x=>x.d>=Date.UTC(lo,0,1)&&x.d<Date.UTC(hi,0,1)),split=Math.floor(tr.length*2/3),A0=tr.slice(0,split),B0=tr.slice(split),lf=lastfit(tr),la=lastfit(A0),lb=lastfit(B0),n=N(tr),full=forest(tr),fa=forest(A0),pr=fa.map((t,l)=>prune(t,B0.filter(x=>x.l===l))),rf=pr.map((t,l)=>refit(t,tr.filter(x=>x.l===l),n,0));
 if(JSON.stringify(pr.map(shape))!==JSON.stringify(rf.map(shape)))throw Error("unchanged structure");
 let cnt=[Array(4096).fill(0),Array(4096).fill(0)];for(let z of tr)cnt[z.y][z.k]++;let lookup=te.map(z=>{let q=cnt[1][z.k]*n[0]-cnt[0][z.k]*n[1];return q===0?lf[z.l]:+(q>0)});
 let dec=[te.map(z=>lf[z.l]),te.map(z=>la[z.l]),te.map(z=>lb[z.l]),lookup,...[full,fa,pr,rf].map(f=>te.map(z=>pred(f[z.l],z)))],y=te.map(x=>x.y),ix=y.map((_,i)=>i),r=rng(20261228+lo);
 function ba(v,ii){let n=[0,0],k=[0,0];for(let i of ii){n[y[i]]++;k[y[i]]+=v[i]}return(k[0]/n[0]+k[1]/n[1])/2}
 let boots=Array.from({length:1000},()=>{let ii=[];while(ii.length<y.length){let k=Math.floor(r()*y.length);for(let z=0;z<30&&ii.length<y.length;z++)ii.push((k+z)%y.length)}return ii});
 let results=names.map((name,j)=>{let ok=dec[j].map((v,i)=>+(v===y[i]));function cmp(b){let diff=ok.map((v,i)=>v-+(dec[b][i]===y[i])),bt=boots.map(ii=>ba(diff,ii)).filter(Number.isFinite).sort((a,b)=>a-b);return {delta:ba(diff,ix),raw_delta:sum(diff)/diff.length,lower:bt[Math.floor(bt.length*.05)],repairs:[0,1].map(k=>diff.filter((v,i)=>v===1&&y[i]===k).length),harms:[0,1].map(k=>diff.filter((v,i)=>v===-1&&y[i]===k).length),flips:dec[j].filter((v,i)=>v!==dec[b][i]).length}}return {name,ba:ba(ok,ix),raw:sum(ok)/ok.length,vsLAST:cmp(0),vsA:cmp(1),vsUnpruned:cmp(5)}});
 out.push({lo,hi,train:tr.length,A:A0.length,B:B0.length,n:y.length,leaves:[full,fa,pr,rf].map(t=>sum(t.map(leaves))),prune_B_flips:B0.filter(z=>pred(pr[z.l],z)!==pred(fa[z.l],z)).length,prune_B_vs_LAST_A:B0.filter(z=>pred(pr[z.l],z)!==la[z.l]).length,classes:[0,1].map(k=>y.filter(v=>v===k).length),results})
}return {fixtures:fix,windows:out}}
if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(run(require("fs").readFileSync(process.argv[2],"utf8")),null,2));
