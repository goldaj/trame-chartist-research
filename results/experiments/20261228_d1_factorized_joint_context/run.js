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
function strata(tr){return [0,1].flatMap(c=>[0,1].map(l=>tr.filter(z=>z.y===c&&z.l===l)))}
function mi(xs,a,b){let q=[.5,.5,.5,.5];for(let z of xs)q[2*z.x[a]+z.x[b]]++;let n=sum(q),r=[q[0]+q[1],q[2]+q[3]],c=[q[0]+q[2],q[1]+q[3]];return sum(q.map((v,k)=>(v/n)*Math.log(v*n/(r[k>>1]*c[k%2]))))}
function tree(st){let edges=[];for(let i=0;i<11;i++)for(let j=i+1;j<11;j++)edges.push([sum(st.map(x=>mi(x,i,j)))/4,i,j]);edges.sort((a,b)=>b[0]-a[0]||a[1]-b[1]||a[2]-b[2]);let parent=Array.from({length:11},(_,i)=>i),adj=Array.from({length:11},()=>[]);function root(i){while(parent[i]!==i)i=parent[i];return i}
for(let [s,a,b] of edges){let u=root(a),v=root(b);if(u!==v){parent[u]=v;adj[a].push(b);adj[b].push(a)}}
let p=new Map([[0,-1]]),todo=[0];while(todo.length){let i=todo.shift();for(let j of adj[i].sort((a,b)=>a-b))if(!p.has(j)){p.set(j,i);todo.push(j)}}A(p.size===11&&sum(adj.map(x=>x.length))===20,"tree");return [...p.entries()].sort((a,b)=>a[0]-b[0])}
const nodes=(a,b)=>Array.from({length:b-a},(_,i)=>[a+i,-1]),chain=Array.from({length:11},(_,i)=>[i,i-1]);
function fit(st,p){return st.map(xs=>p.map(([node,pa])=>{let m=pa<0?[[.5,.5]]:[[.5,.5],[.5,.5]];for(let z of xs)m[pa<0?0:z.x[pa]][z.x[node]]++;return m.map(a=>a.map(v=>v/sum(a)))}))}
function ll(x,m,p,rev=false){let a=0,ii=p.map((_,i)=>i);if(rev)ii.reverse();for(let i of ii){let [node,pa]=p[i];a+=Math.log(m[i][pa<0?0:x[pa]][x[node]])}return a}
function norm(m,p){let active=p.map(a=>a[0]);for(let q of m){let s=0;for(let a=0;a<2**active.length;a++){let x=Array(11).fill(0);for(let j=0;j<active.length;j++)x[active[j]]=(a>>j)&1;let y=ll(x,q,p);A(Math.abs(y-ll(x,q,p,true))<1e-10,"order");s+=Math.exp(y)}A(Math.abs(s-1)<1e-10,"norm")}return m.length*2**active.length}
let dup=[];for(let c=0;c<2;c++)for(let i=0;i<100;i++){let b=c?+(i>=80):+(i>=20);dup.push({x:[b,b],y:c,l:0})}
let u=fit(strata(dup),nodes(0,2)),v=fit(strata(dup),[[0,-1],[1,0]]),z=[1,1],dupn=Math.abs(ll(z,u[0],nodes(0,2))-ll(z,u[2],nodes(0,2))),dupc=Math.abs(ll(z,v[0],[[0,-1],[1,0]])-ll(z,v[2],[[0,-1],[1,0]]));A(dupn>dupc,"duplicate");
let checks=0,out=[],names=["LAST","NB-SIGN","NB-CANDLE","NB-ALL","CHAIN-ALL","TREE-ALL","LOOKUP"];
for(let lo of [2015,2016,2017,2018,2019,2020]){
 let hi=lo===2020?2022:lo+1,tr=cases.filter(x=>x.d<Date.UTC(lo,0,1)),te=cases.filter(x=>x.d>=Date.UTC(lo,0,1)&&x.d<Date.UTC(hi,0,1)),st=strata(tr),N=[st[0].length+st[1].length,st[2].length+st[3].length],f=[st.slice(0,2),st.slice(2,4)].map(a=>a.map(z=>(z.length+.5)/(sum(a.map(z=>z.length))+1))),unbase=Array.from({length:2},(_,l)=>+(st[2+l].length*N[0]>st[l].length*N[1])),b=te.map(z=>f[1][z.l]/(f[0][z.l]+f[1][z.l]));
 let pars=[nodes(0,7),nodes(7,11),nodes(0,11),chain,tree(st)],models=pars.map(p=>{let m=fit(st,p);checks+=norm(m,p);return m}),ps=[b,...pars.map((p,j)=>te.map(z=>{let m=models[j],a=Math.log(f[0][z.l])+ll(z.x,m[z.l],p),b=Math.log(f[1][z.l])+ll(z.x,m[2+z.l],p);return 1/(1+Math.exp(a-b))}))];
 let cnt=[Array(4096).fill(0),Array(4096).fill(0)];for(let z of tr)cnt[z.y][z.k]++;let lookup=te.map(z=>{let q=cnt[1][z.k]*N[0]-cnt[0][z.k]*N[1];return q===0?unbase[z.l]:+(q>0)});let dec=ps.map(p=>p.map(v=>+(v>.5)));dec.push(lookup);
 let y=te.map(x=>x.y),ix=y.map((_,i)=>i),r=rng(20261228+lo);
 function ba(v,ii){let n=[0,0],k=[0,0];for(let i of ii){n[y[i]]++;k[y[i]]+=v[i]}return(k[0]/n[0]+k[1]/n[1])/2}
 let boots=Array.from({length:1000},()=>{let ii=[];while(ii.length<y.length){let k=Math.floor(r()*y.length);for(let z=0;z<30&&ii.length<y.length;z++)ii.push((k+z)%y.length)}return ii});
 let results=names.map((name,j)=>{let ok=dec[j].map((v,i)=>+(v===y[i]));function cmp(b){let diff=ok.map((v,i)=>v-+(dec[b][i]===y[i])),bt=boots.map(ii=>ba(diff,ii)).filter(Number.isFinite).sort((a,b)=>a-b);return {delta:ba(diff,ix),raw_delta:sum(diff)/diff.length,lower:bt[Math.floor(bt.length*.05)],repairs:[0,1].map(k=>diff.filter((v,i)=>v===1&&y[i]===k).length),harms:[0,1].map(k=>diff.filter((v,i)=>v===-1&&y[i]===k).length),flips:dec[j].filter((v,i)=>v!==dec[b][i]).length}}return {name,ba:ba(ok,ix),raw:sum(ok)/ok.length,balanced_nll:j<6?ba(ps[j].map((p,i)=>-Math.log(y[i]?p:1-p)),ix):null,vsLast:cmp(0),vsLookup:cmp(6)}});
 out.push({lo,hi,train:tr.length,n:y.length,lookup_support:cnt[0].filter((v,i)=>v+cnt[1][i]>0).length,lookup_unseen:te.filter(z=>cnt[0][z.k]+cnt[1][z.k]===0).length,lookup_train_max:.5*sum(cnt[0].map((v,i)=>Math.max(v/N[0],cnt[1][i]/N[1]))),classes:[0,1].map(k=>y.filter(v=>v===k).length),results})
}return {normalization_checks:checks,duplicate_fixture:{nb:dupn,chain:dupc},windows:out}}
if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(run(require("fs").readFileSync(process.argv[2],"utf8")),null,2));
