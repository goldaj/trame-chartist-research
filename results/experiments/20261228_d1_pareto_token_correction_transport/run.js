function run(raw){
const A=(x,m)=>{if(!x)throw Error(m)};let h=0xcbf29ce484222325n;for(let i=0;i<raw.length;i++)h=((h^BigInt(raw.charCodeAt(i)))*0x100000001b3n)&0xffffffffffffffffn;A(h.toString(16)==="8bc16902c74ab2e0","hash");
const rows=raw.trimEnd().split("\n").slice(1).map(l=>{let a=l.split(",");return {d:Date.parse(a[0].replace(" ","T")),c:+a[4]}});A(rows.length===3653&&rows[0].d===Date.UTC(2012,0,1)&&rows.at(-1).d===Date.UTC(2021,11,31),"dates");A(rows.every((r,i)=>r.c>0&&(!i||r.d-rows[i-1].d===86400000)),"grid");

const sum=a=>a.reduce((x,y)=>x+y,0);function rng(seed){return()=>{seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return(seed>>>0)/4294967296}}
const pop=x=>{let n=0;for(;x;x&=x-1)n++;return n};
let K=Array.from({length:256},(_,i)=>Array.from({length:256},(_,j)=>.125**pop(i^j)*.875**(8-pop(i^j))));A(K.every(a=>Math.abs(sum(a)-1)<1e-12),"kernel");
let u=rows.slice(1).map((r,i)=>+(r.c>rows[i].c)),cases=[];for(let t=7;t<u.length-1;t++){let w=u.slice(t-7,t+1).reduce((a,b)=>a*2+b,0);cases.push({w,l:w&1,s:Math.abs(pop(w)-4),y:u[t+1],d:rows[t+2].d})}
let fit=cases.filter(x=>x.d<Date.UTC(2015,0,1)),cal=cases.filter(x=>x.d>=Date.UTC(2015,0,1)&&x.d<Date.UTC(2017,0,1)),full=fit.concat(cal);
function predict(xs,ts){
 let fc=[0,1].map(y=>{let a=Array(256).fill(4/256);for(let x of xs)if(x.y===y)a[x.w]++;let n=sum(a);return a.map(v=>v/n)});
 let f0=fc.map(a=>[sum(a.filter((_,i)=>!(i&1))),sum(a.filter((_,i)=>i&1))]);
 let f2=fc.map(a=>{let b=Array(256).fill(0);for(let i=0;i<256;i++)for(let j=0;j<256;j++)b[j]+=a[i]*K[i][j];return b});
 return [f0,fc,f2].map((f,j)=>ts.map(x=>{let k=j?x.w:x.l;return +(f[1][k]/(f[0][k]+f[1][k])>.5+1e-12)}))
}
let dcal=predict(fit,cal),classes=[0,1].map(k=>cal.filter(x=>x.y===k).length),rules=[],calinfo=[];
for(let j=1;j<=2;j++){
 let gates=[[],[],[]],nall=0;
 for(let k=0;k<5;k++){let g=[0,0],n=0;cal.forEach((x,i)=>{if(x.s!==k||dcal[j][i]===dcal[0][i])return;n++;g[x.y]+=+(dcal[j][i]===x.y)-+(dcal[0][i]===x.y)});nall+=n;if(n<12)continue;
 if(g[0]/classes[0]+g[1]/classes[1]>0)gates[0].push(k);if(sum(g)>0)gates[1].push(k);
 if(Math.min(...g)>=0&&Math.max(...g)>0){A(gates[0].includes(k)&&gates[1].includes(k),"Pareto implication");gates[2].push(k)}
 }rules.push(...gates);calinfo.push({name:["WORD","DIFFUSE"][j-1],disagree:nall,cells:gates.map(a=>a.length)})
}
let out=[];for(let [menu,tr] of [["FIXED",fit],["REFIT",full]])for(let lo of [2017,2018,2019,2020]){
 let hi=lo===2020?2022:lo+1,te=cases.filter(x=>x.d>=Date.UTC(lo,0,1)&&x.d<Date.UTC(hi,0,1)),d=predict(tr,te),y=te.map(x=>x.y),ix=y.map((_,i)=>i),names=["LAST","WORD","DIFFUSE"],dec=d.slice(),route=[];
 for(let j=0;j<6;j++){let alt=1+Math.floor(j/3),nm=["WORD","DIFFUSE"][alt-1]+"-"+["BA","RAW","PARETO"][j%3],mask=te.map(x=>rules[j].includes(x.s)),v=mask.map((ok,i)=>ok?d[alt][i]:d[0][i]);dec.push(v);names.push(nm);route.push({name:nm,cells:rules[j].length,selected:sum(mask.map(Number)),changed:v.filter((x,i)=>x!==d[0][i]).length})}
 let r=rng(20261228+lo);
 function ba(v,ii){let n=[0,0],k=[0,0];for(let i of ii){n[y[i]]++;k[y[i]]+=v[i]}return(k[0]/n[0]+k[1]/n[1])/2}
 let boots=Array.from({length:1000},()=>{let ii=[];while(ii.length<y.length){let k=Math.floor(r()*y.length);for(let z=0;z<30&&ii.length<y.length;z++)ii.push((k+z)%y.length)}return ii});
 const low=a=>{let b=a.filter(Number.isFinite).sort((a,b)=>a-b);return b[Math.floor(b.length*.05)]};
 let results=names.map((name,j)=>{let ok=dec[j].map((v,i)=>+(v===y[i])),diff=ok.map((v,i)=>v-+(d[0][i]===y[i])),R=[0,1].map(k=>diff.filter((v,i)=>v===1&&y[i]===k).length),H=[0,1].map(k=>diff.filter((v,i)=>v===-1&&y[i]===k).length);return {name,ba:ba(ok,ix),accuracy:sum(ok)/ix.length,recall:[0,1].map(k=>sum(ok.filter((_,i)=>y[i]===k))/y.filter(v=>v===k).length),vsLAST:{delta:ba(diff,ix),lower:low(boots.map(ii=>ba(diff,ii))),raw_delta:sum(diff)/ix.length,raw_lower:low(boots.map(ii=>sum(ii.map(i=>diff[i]))/ii.length)),repairs:R,harms:H,flips:sum(R)+sum(H)}}})
 out.push({menu,lo,hi,n:y.length,train:tr.length,route,results})
}return {fit:fit.length,cal:cal.length,calinfo,windows:out}
}
if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(run(require("fs").readFileSync(process.argv[2],"utf8")),null,2));
