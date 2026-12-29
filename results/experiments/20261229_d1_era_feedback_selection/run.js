function run(raw){
const A=(x,m)=>{if(!x)throw Error(m)};let h=0xcbf29ce484222325n;for(let i=0;i<raw.length;i++)h=((h^BigInt(raw.charCodeAt(i)))*0x100000001b3n)&0xffffffffffffffffn;A(h.toString(16)==="8bc16902c74ab2e0","hash");
function cents(s){A(/^\d+(?:\.\d{1,2})?$/.test(s),"decimal");let [a,b=""]=s.split(".");return 100*Number(a)+Number((b+"00").slice(0,2))}
const rows=raw.trimEnd().split("\n").slice(1).map(l=>{let a=l.split(",");return {d:Date.parse(a[0].replace(" ","T")),o:cents(a[1]),h:cents(a[2]),l:cents(a[3]),c:cents(a[4]),v:Math.round(Number(a[5])*1e8)}});A(rows.length===3653&&rows[0].d===Date.UTC(2012,0,1)&&rows.at(-1).d===Date.UTC(2021,11,31),"dates");A(rows.every((r,i)=>Number.isSafeInteger(r.v)&&r.v>=0&&r.l>0&&r.l<=Math.min(r.o,r.c)&&Math.max(r.o,r.c)<=r.h&&(!i||r.d-rows[i-1].d===86400000)),"grid");

const sum=a=>a.reduce((x,y)=>x+y,0);function rng(seed){return()=>{seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return(seed>>>0)/4294967296}}















const names=["LAST-FULL","COUNT-FULL","LAST-RECENT","COUNT-RECENT","LAST-NEARWORD","COUNT-NEARWORD","LAST-PASTBA","COUNT-PASTBA","LAST-ANTIBA","COUNT-ANTIBA","LAST-JOINT-RANK","COUNT-JOINT-RANK"];
const sizes=[2,18,256];
function feature(i,rs){let sign=j=>+(rs[j].c>rs[j-1].c),a=Array.from({length:8},(_,k)=>sign(i-7+k));let s=a[7];return [s,9*s+sum(a),a.reduce((n,x)=>2*n+x,0)]}
function hist(z,j){let n=Array(sizes[j]).fill(4/sizes[j]);for(let a of z)n[a.k[j]]++;return n.map(v=>v/(z.length+4))}
function tv(a,b){return .5*sum(a.map((x,i)=>Math.abs(x-b[i])))}
let synthetic=0;
function rankOrder(v,sign){return v.map((_,j)=>j).sort((a,b)=>sign*(v[a]-v[b])||b-a)}
function ranks(v,sign){let ord=rankOrder(v,sign),r=v.map((_,i)=>ord.indexOf(i));return r}
for(let a=0;a<4;a++)for(let b=0;b<4;b++)for(let c=0;c<4;c++)for(let d=0;d<4;d++){let x=[a,b,c,d],r=ranks(x,1),q=ranks(x,-1);A(new Set(r).size===4&&new Set(q).size===4&&x[rankOrder(x,1)[0]]===Math.min(...x)&&x[rankOrder(x,-1)[0]]===Math.max(...x),"ranks");synthetic++}
let cases=[],prefix=0;for(let i=32;i<rows.length-1;i++){let k=feature(i,rows);if(i%31===0){A(JSON.stringify(k)===JSON.stringify(feature(i,rows.slice(0,i+1))),"prefix");prefix++}cases.push({d:rows[i+1].d,y:+(rows[i+1].c>rows[i].c),k})}
function fit(tr){return sizes.slice(0,2).map((sz,j)=>{let a=Array.from({length:2},()=>Array(sz).fill(0)),n=[0,0];for(let z of tr){a[z.y][z.k[j]]++;n[z.y]++}return Array.from({length:sz},(_,k)=>{let u=(a[0][k]+4/sz)/(n[0]+4),v=(a[1][k]+4/sz)/(n[1]+4);return v/(u+v)})})}
function predict(f,z){return f.map((p,j)=>+(p[z.k[j]]>.5))}
function pastBA(era,past,j){let n=[0,0],ok=[0,0];for(let v of past){n[v.y]++;ok[v.y]+=+(predict(era.fit,v)[j]===v.y)}return n.every(x=>x>0)?(ok[0]/n[0]+ok[1]/n[1])/2:.5}
let out=[];
for(let lo=2015;lo<=2020;lo++){let hi=lo===2020?2022:lo+1,bound=Date.UTC(lo-1,0,1),start=Date.UTC(lo,0,1),end=Date.UTC(hi,0,1);let tr=cases.filter(x=>x.d<bound),full=fit(tr),te=cases.filter(x=>x.d>=start&&x.d<end);let by={};for(let z of tr){let year=new Date(z.d).getUTCFullYear();(by[year]??=[]).push(z)}let eras=Object.entries(by).filter(([yr,z])=>z.length>=180).map(([yr,z])=>({yr:Number(yr),n:z.length,fit:fit(z),hw:hist(z,2)}));let last=eras.at(-1),all=names.map(()=>[]),chosen=Array.from({length:7},()=>[]);let te0=cases.findIndex(z=>z.d===te[0].d);
for(let i=0;i<te.length;i++){let z=te[i],at=te0+i,ctx=cases.slice(at-89,at+1),past=cases.slice(at-90,at);A(ctx.length===90&&past.length===90&&ctx.at(-1)===z&&past.at(-1).d<z.d&&past[0].d>=bound,"time");
function select(past,ctx){let dw=eras.map(e=>tv(hist(ctx,2),e.hw)),nw=rankOrder(dw,1)[0],r1=ranks(dw,1);let sel=[nw];for(let j=0;j<2;j++){let v=eras.map(e=>pastBA(e,past,j)),r2=ranks(v,-1);sel.push(rankOrder(v,-1)[0],rankOrder(v,1)[0],rankOrder(r1.map((r,k)=>r+r2[k]),1)[0])}return sel}
let sel=select(past,ctx);if(i%31===0){let changed=ctx.map(v=>({...v,y:1-v.y}));A(JSON.stringify(sel)===JSON.stringify(select(past,changed)),"current labels excluded")}
sel.forEach((v,j)=>chosen[j].push(v));
let pred=[...predict(full,z),...predict(last.fit,z),...predict(eras[sel[0]].fit,z),predict(eras[sel[1]].fit,z)[0],predict(eras[sel[4]].fit,z)[1],predict(eras[sel[2]].fit,z)[0],predict(eras[sel[5]].fit,z)[1],predict(eras[sel[3]].fit,z)[0],predict(eras[sel[6]].fit,z)[1]];pred.forEach((v,j)=>all[j].push(v))}
let y=te.map(z=>z.y),ix=y.map((_,i)=>i),rd=rng(20261229+lo);let boots=Array.from({length:1000},()=>{let ii=[];while(ii.length<y.length){let k=Math.floor(rd()*y.length);for(let j=0;j<30&&ii.length<y.length;j++)ii.push((k+j)%y.length)}return ii});
function ba(v,ii){let n=[0,0],k=[0,0];for(let i of ii){n[y[i]]++;k[y[i]]+=v[i]}return(k[0]/n[0]+k[1]/n[1])/2}
const results=all.map((d,j)=>{const ok=d.map((v,i)=>+(v===y[i]));function compare(b){let diff=ok.map((v,i)=>v-+(all[b][i]===y[i])),bt=boots.map(ii=>ba(diff,ii)).filter(Number.isFinite).sort((a,b)=>a-b);return{delta:ba(diff,ix),lower:bt[Math.floor(bt.length*.05)],repairs:diff.filter(v=>v===1).length,harms:diff.filter(v=>v===-1).length,flips:d.filter((v,i)=>v!==all[b][i]).length}}return{name:names[j],ba:ba(ok,ix),vsLAST:compare(0),vsCOUNT:compare(1),vsRECENT:compare(j%2?3:2),vsNEAR:compare(j%2?5:4),vsANTI:compare(j%2?9:8)}});
out.push({lo,hi,n:y.length,train:tr.length,epochs:eras.map(e=>e.yr),switches:chosen.map(z=>z.slice(1).filter((v,i)=>v!==z[i]).length),diffNear:chosen.slice(1).map(z=>z.filter((v,i)=>v!==chosen[0][i]).length),results})}return {origins:cases.length,synthetic,prefix,windows:out}}
if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(run(require("fs").readFileSync(process.argv[2],"utf8")),null,2));
