function run(raw){
const A=(x,m)=>{if(!x)throw Error(m)};let h=0xcbf29ce484222325n;for(let i=0;i<raw.length;i++)h=((h^BigInt(raw.charCodeAt(i)))*0x100000001b3n)&0xffffffffffffffffn;A(h.toString(16)==="8bc16902c74ab2e0","hash");
const rows=raw.trimEnd().split("\n").slice(1).map(l=>{let a=l.split(",");return {d:Date.parse(a[0].replace(" ","T")),o:+a[1],h:+a[2],l:+a[3],c:+a[4],v:+a[5]}});A(rows.length===3653&&rows[0].d===Date.UTC(2012,0,1)&&rows.at(-1).d===Date.UTC(2021,11,31),"dates");A(rows.every((r,i)=>Number.isFinite(r.v)&&r.v>=0&&r.l>0&&r.l<=Math.min(r.o,r.c)&&Math.max(r.o,r.c)<=r.h&&(!i||r.d-rows[i-1].d===86400000)),"grid");

const sum=a=>a.reduce((x,y)=>x+y,0);function rng(seed){return()=>{seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return(seed>>>0)/4294967296}}

function med(a){let b=a.slice().sort((x,y)=>x-y);return (b[(b.length-1)>>1]+b[b.length>>1])/2}
const rr=rows.map((r,i)=>i?Math.log(r.c/rows[i-1].c):0),vol=rows.map(r=>r.v),rg=rows.map(r=>Math.log(r.h/r.l)),abs=rr.map(Math.abs),sign=rows.map((r,i)=>i?+(r.c>rows[i-1].c):0);
let cases=[];
for(let t=33;t<rows.length-1&&rows[t+1].d<Date.UTC(2020,0,1);t++){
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

let checks=0;
for(let n=1;n<=8;n++)for(let y=0;y<2**n;y++)for(let d=0;d<2**n;d++)for(let c of [0,1]){let g=[0,0],flips=0,bad=0;
for(let j=0;j<n;j++){let z=(y>>j)&1,p=(d>>j)&1;if(p!==c){flips++;bad+=+(z===c)}g[z]+=+(p===z)- +(c===z)}
A((g[0]>=0&&g[1]>=0&&sum(g)>0)===(flips>0&&bad===0),"purity");checks++}
function audit(t,b,n,stats){if(!t.children)return {...t};let ss=[b.filter(x=>!x.x[t.f]),b.filter(x=>x.x[t.f])],node={...t,children:t.children.map((v,i)=>audit(v,ss[i],n,stats))};let c=N(b),g=[0,0],flips=0,bad=0;
for(let z of b){let p=pred(node,z);g[z.y]+= +(p===z.y)- +(t.pred===z.y);if(p!==t.pred){flips++;bad+=+(z.y===t.pred)}}
let support=c[0]>=5&&c[1]>=5,ok=g[0]>=0&&g[1]>=0&&sum(g)>0;A(ok===(flips>0&&bad===0),"actual purity");stats.examined++;stats.flips+= +(flips>0);stats.support+=+support;
if(support){stats.support_and_flip+= +(flips>0);stats.posBA+= +(g[0]*n[1]+g[1]*n[0]>0);stats.posRaw+= +(sum(g)>0);stats.posBA_impure+= +(g[0]*n[1]+g[1]*n[0]>0&&bad>0);stats.posRaw_impure+= +(sum(g)>0&&bad>0);stats.accepted+=+ok}
if(support&&ok)return node;return {pred:t.pred,depth:t.depth}}
let out=[];
for(let lo of [2015,2016,2017,2018,2019,2020]){
 let tr=cases.filter(x=>x.d<Date.UTC(lo,0,1)),split=Math.floor(tr.length*2/3),A0=tr.slice(0,split),B0=tr.slice(split),fa=forest(A0),stats={examined:0,flips:0,support:0,support_and_flip:0,posBA:0,posRaw:0,posBA_impure:0,posRaw_impure:0,accepted:0},pr=fa.map((t,l)=>audit(t,B0.filter(x=>x.l===l),N(B0),stats));
 let original=fa.map((t,l)=>prune(t,B0.filter(x=>x.l===l)));A(JSON.stringify(pr)===JSON.stringify(original),"parity");
 out.push({lo,train:tr.length,A:A0.length,B:B0.length,leaves_before:sum(fa.map(leaves)),leaves_after:sum(pr.map(leaves)),B_flips:B0.filter(z=>pred(pr[z.l],z)!==pred(fa[z.l],z)).length,...stats})
}
return {checks,out,synthetic_probability:[.55,.6,.7,.8,.9].flatMap(q=>[1,5,10,20,40].map(k=>({q,k,p:q**k})))}
}if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(run(require("fs").readFileSync(process.argv[2],"utf8")),null,2));