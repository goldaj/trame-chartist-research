function run(raw){
let assert=(x,m)=>{if(!x)throw Error(m)};
let h=0xcbf29ce484222325n;for(let i=0;i<raw.length;i++)h=((h^BigInt(raw.charCodeAt(i)))*0x100000001b3n)&0xffffffffffffffffn;assert(h.toString(16)==="8bc16902c74ab2e0","hash");
let rows=raw.trimEnd().split("\n").slice(1).map(l=>{let a=l.split(",");return {d:Date.parse(a[0].replace(" ","T")),c:+a[4]}});assert(rows.length===3653&&rows[0].d===Date.UTC(2012,0,1)&&rows.at(-1).d===Date.UTC(2021,11,31),"dates");assert(rows.every((r,i)=>r.c>0&&(!i||r.d-rows[i-1].d===86400000)),"grid");let s=rows.slice(1).map((r,i)=>+(r.c>rows[i].c));
const D=8,L=Math.log(2);
function fresh(){return {n:Array.from({length:512},()=>[0,0]),k:new Float64Array(512),w:new Float64Array(512)}}
function path(s,t,rev){let bits=Array.from({length:D},(_,i)=>s[t-i]);if(rev)bits.reverse();let p=[1];for(let b of bits)p.push(2*p.at(-1)+b);return p}
function lse(a,b){let m=Math.max(a,b);return m+Math.log(Math.exp(a-m)+Math.exp(b-m))}
function update(tree,p,y,commit){let lastW=0;for(let d=D;d>=0;d--){let j=p[d],n=tree.n[j],k=tree.k[j]+Math.log((n[y]+.5)/(n[0]+n[1]+1)),w=d===D?k:lse(k,lastW+tree.w[p[d+1]^1])-L;if(commit){tree.n[j][y]++;tree.k[j]=k;tree.w[j]=w}lastW=w}return lastW}
function prob(tree,p){let w=tree.w[1],a=Math.exp(update(tree,p,0,false)-w),b=Math.exp(update(tree,p,1,false)-w);assert(Math.abs(a+b-1)<1e-9,"probability conservation");return b}
function kt(tree,k){let n=tree.n[k];return(n[1]+.5)/(n[0]+n[1]+1)}
let fixture=fresh(),p=path([1,0,1,1,0,0,1,0],7,false);assert(Math.abs(prob(fixture,p)-.5)<1e-12,"empty");let before=prob(fixture,p);update(fixture,p,0,false);assert(prob(fixture,p)===before,"hypothetical immutable");update(fixture,p,1,true);assert(prob(fixture,p)>.5,"learn");
let tr=[],te=[];for(let t=7;t<s.length-1;t++){let r={t,y:s[t+1],d:rows[t+2].d};(r.d<Date.UTC(2020,0,1)?tr:te).push(r)}assert(te.length===731&&tr.at(-1).d<te[0].d,"split");let train=fresh(),rev=fresh();for(let r of tr){update(train,path(s,r.t,false),r.y,true);update(rev,path(s,r.t,true),r.y,true)}
let online={n:train.n.map(a=>a.slice()),k:Float64Array.from(train.k),w:Float64Array.from(train.w)},prior=tr.reduce((a,r)=>a+r.y,0)/tr.length,names=["LAST","KT8","CTW-FROZEN","CTW-ONLINE","CTW-REVERSE","KT0"],pout=names.map(()=>[]);
for(let r of te){let p=path(s,r.t,false),q=path(s,r.t,true),c=prob(online,p);
let v=[kt(train,p[1]),kt(train,p.at(-1)),prob(train,p),c,prob(rev,q),kt(train,1)];v.forEach((v,j)=>pout[j].push(v));assert(prob(online,p)===c,"pre-update");update(online,p,r.y,true)}
let hard=pout.map(p=>p.map(v=>+(v>prior))),y=te.map(r=>r.y),idx=te.map((_,i)=>i);
function met(p,j){let n=[0,0],k=[0,0],b=0,l=0;for(let i of idx){let z=y[i];n[z]++;k[z]+=+(hard[j][i]===z);b+=(p[i]-z)**2;let v=Math.min(1-1e-12,Math.max(1e-12,p[i]));l-=Math.log(z?v:1-v)}return {ba:(k[0]/n[0]+k[1]/n[1])/2,brier:b/n.length*2/te.length,logloss:l/te.length}}
let base=met(pout[0],0);let seed=20261227;function rng(){seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return(seed>>>0)/4294967296}let boot=Array.from({length:1000},()=>{let ix=[];while(ix.length<te.length){let s=Math.floor(rng()*te.length);for(let z=0;z<30&&ix.length<te.length;z++)ix.push((s+z)%te.length)}return ix});
let results=names.map((name,j)=>{let m=met(pout[j],j),p=hard[j],bp=hard[0],d=p.map((v,i)=>+(v===y[i])-+(bp[i]===y[i]));let b=boot.map(ix=>{let n=[0,0],k=[0,0];for(let i of ix){n[y[i]]++;k[y[i]]+=d[i]}return(k[0]/n[0]+k[1]/n[1])/2}).sort((a,b)=>a-b);
let n=[0,0],fl=[0,0],rp=[0,0];for(let i of idx){n[y[i]]++;fl[y[i]]+=+(p[i]!==bp[i]);rp[y[i]]+=+(d[i]===1)}return{name,...m,delta:m.ba-base.ba,lower:b[49],repairs:d.filter(v=>v===1).length,harms:d.filter(v=>v===-1).length,flips:p.filter((v,i)=>v!==bp[i]).length,changedMass:(fl[0]/n[0]+fl[1]/n[1])/2,oracleRepairMass:(rp[0]/n[0]+rp[1]/n[1])/2}});
return {fixtures:"PASS",data_fnv1a64:h.toString(16),train:tr.length,monitor:te.length,results}
}
if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(run(require("fs").readFileSync(process.argv[2],"utf8")),null,2));
