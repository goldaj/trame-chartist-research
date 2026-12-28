function run(raw){
const A=(x,m)=>{if(!x)throw Error(m)};let h=0xcbf29ce484222325n;for(let i=0;i<raw.length;i++)h=((h^BigInt(raw.charCodeAt(i)))*0x100000001b3n)&0xffffffffffffffffn;A(h.toString(16)==="8bc16902c74ab2e0","hash");
const rows=raw.trimEnd().split("\n").slice(1).map(l=>{let a=l.split(",");return {d:Date.parse(a[0].replace(" ","T")),o:+a[1],h:+a[2],l:+a[3],c:+a[4],v:+a[5]}});A(rows.length===3653&&rows[0].d===Date.UTC(2012,0,1)&&rows.at(-1).d===Date.UTC(2021,11,31),"dates");A(rows.every((r,i)=>Number.isFinite(r.v)&&r.v>=0&&r.l>0&&r.l<=Math.min(r.o,r.c)&&Math.max(r.o,r.c)<=r.h&&(!i||r.d-rows[i-1].d===86400000)),"grid");

const sum=a=>a.reduce((x,y)=>x+y,0);function rng(seed){return()=>{seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return(seed>>>0)/4294967296}}


const u=rows.filter(z=>z.d<Date.UTC(2013,0,1)).map((r,i)=>i?+(r.c>rows[i-1].c):0);
let ct=[[1n,1n],[1n,1n]],mg=[1n,1n];for(let i=2;i<u.length;i++){ct[u[i-1]][u[i]]++;mg[u[i]]++}
let modes=[ct,[mg,mg],ct.map(r=>[r[1],r[0]]),[[1n,1n],[1n,1n]]],names=["INFO","IID","REVERSE","FIXED"],out=[],groups=new Map,letterGroups=new Map,checks=0;
function evaluate(seq,prev,t){let den=t.map(r=>r[0]+r[1]),a=1n,b=1n,counts=[0,0,0,0],bits=0,first=null,floatFirst=null,start=prev;
 for(let j=0;j<seq.length;j++){let x=seq[j];a*=t[prev][x];b*=den[prev];counts[2*prev+x]++;bits-=Math.log2(Number(t[prev][x])/Number(den[prev]));
 let Aprod=1n,Bprod=1n;for(let i=0;i<4;i++){Aprod*=t[i>>1][i%2]**BigInt(counts[i]);Bprod*=den[i>>1]**BigInt(counts[i])}A(a*Bprod===b*Aprod,"count product");checks++;
 if(first===null&&(j===7||(j>=1&&16n*a<=b)))first=j+1;
 if(floatFirst===null&&(j===7||(j>=1&&bits>=4)))floatFirst=j+1;prev=x}
 A(first===floatFirst,"float agreement");return{first,counts,a:String(a),b:String(b)}
}
for(let prev of [0,1])for(let w=0;w<256;w++){let seq=Array.from({length:8},(_,j)=>(w>>j)&1),q=modes.map(t=>evaluate(seq,prev,t));
 A(q[3].first===4,"uniform");let key=[prev,...q[0].counts].join(","),lkey=[prev,sum(seq)].join(",");let z={prev,seq,first:q[0].first,counts:q[0].counts,a:q[0].a,b:q[0].b};
 if(!groups.has(key))groups.set(key,[]);groups.get(key).push(z);if(!letterGroups.has(lkey))letterGroups.set(lkey,[]);letterGroups.get(lkey).push(z);
 out.push(q.map(x=>x.first))}
let groupStats=(g,verify)=>{let ambiguous=0,words=0,maxSpread=0,witness=null;
 for(let a of g.values()){if(verify)A(a.every(z=>z.a===a[0].a&&z.b===a[0].b),"full product equality");let lens=a.map(z=>z.first),spread=Math.max(...lens)-Math.min(...lens);
 if(spread){ambiguous++;words+=a.length;if(spread>maxSpread){maxSpread=spread;let x=a.find(z=>z.first===Math.min(...lens)),y=a.find(z=>z.first===Math.max(...lens));witness={prev:x.prev,wordA:x.seq.join(""),wordB:y.seq.join(""),firstA:x.first,firstB:y.first,counts:x.counts}}}}
 return{groups:g.size,ambiguous,words,maxSpread,witness}}
let ts=groupStats(groups,true),ls=groupStats(letterGroups,false);delete ls.witness;
return{checks,cases:out.length,windows:names.map((name,i)=>({name,counts:Array.from({length:7},(_,j)=>out.filter(a=>a[i]===j+2).length),diffFixed:out.filter(a=>a[i]!==a[3]).length,diffINFO:out.filter(a=>a[i]!==a[0]).length})),transitionGroups:ts,letterGroups:ls}
}
if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(run(require("fs").readFileSync(process.argv[2],"utf8")),null,2));
