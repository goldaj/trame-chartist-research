function run(raw){
const A=(x,m)=>{if(!x)throw Error(m)};let h=0xcbf29ce484222325n;for(let i=0;i<raw.length;i++)h=((h^BigInt(raw.charCodeAt(i)))*0x100000001b3n)&0xffffffffffffffffn;A(h.toString(16)==="8bc16902c74ab2e0","hash");
function cents(s){A(/^\d+(?:\.\d{1,2})?$/.test(s),"decimal");let [a,b=""]=s.split(".");return 100*Number(a)+Number((b+"00").slice(0,2))}
const rows=raw.trimEnd().split("\n").slice(1).map(l=>{let a=l.split(",");return {d:Date.parse(a[0].replace(" ","T")),o:cents(a[1]),h:cents(a[2]),l:cents(a[3]),c:cents(a[4]),v:Math.round(Number(a[5])*1e8)}});A(rows.length===3653&&rows[0].d===Date.UTC(2012,0,1)&&rows.at(-1).d===Date.UTC(2021,11,31),"dates");A(rows.every((r,i)=>Number.isSafeInteger(r.v)&&r.v>=0&&r.l>0&&r.l<=Math.min(r.o,r.c)&&Math.max(r.o,r.c)<=r.h&&(!i||r.d-rows[i-1].d===86400000)),"grid");

const sum=a=>a.reduce((x,y)=>x+y,0);function rng(seed){return()=>{seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return(seed>>>0)/4294967296}}











function event(a,b){let f=+(a.c<b.l||a.c>b.h),back=+(b.c<a.l||b.c>a.h),sep=+(a.l>b.h||a.h<b.l);A(!sep||f&&back,"sep implies both");A(!f||(a.c>b.h)===(a.c>b.c),"FWD sign");A(!back||(b.c<a.l)===(a.c>b.c),"BACK sign");return [f,back,sep]}
function keyof(a,b,p){let s=+(a.c>b.c),[f,k,d]=event(a,b),[q,z]=event(b,p);return [s,2*s+f,2*s+k,3*s+f+k,4*s+2*f+k,8*s+4*f+2*k+d,4*s+2*q+z,2*s+ +(2*a.c>a.h+a.l)]}
let xs=[];for(let lo=0;lo<=4;lo++)for(let hi=lo;hi<=4;hi++)for(let c=lo;c<=hi;c++)xs.push({l:lo,h:hi,c});
let legal=new Set(),legalJoint=new Set(),fixtures=0,bothOverlap=0,fixtureSep=0;for(let a of xs)for(let b of xs){let [f,k,d]=event(a,b),s=+(a.c>b.c);legal.add(8*s+4*f+2*k+d);legalJoint.add(4*s+2*f+k);fixtures++;bothOverlap+=f&&k&&!d;fixtureSep+=d}
A(fixtures===1225&&bothOverlap>0,"fixtures");
const names=["LAST","FWD","BACK","COUNT","JOINT","JOINT-SEP","LAG-JOINT","OWNLOC"],sizes=[2,4,4,6,8,16,8,4]
let cases=[];for(let t=38;t<rows.length-1;t++){let a=rows[t],b=rows[t-1],p=rows[t-2],k=keyof(a,b,p);A(k.every((v,j)=>v>=0&&v<sizes[j]),"alphabet")
 cases.push({k,y:+(rows[t+1].c>a.c),d:rows[t+1].d,event:event(a,b)})
}
let out=[];for(let lo of [2015,2016,2017,2018,2019,2020]){let hi=lo===2020?2022:lo+1,tr=cases.filter(x=>x.d<Date.UTC(lo,0,1)),te=cases.filter(x=>x.d>=Date.UTC(lo,0,1)&&x.d<Date.UTC(hi,0,1)),y=te.map(x=>x.y),ix=y.map((_,i)=>i),r=rng(20261228+lo),all=[];function ba(v,ii){let n=[0,0],k=[0,0];for(let i of ii){n[y[i]]++;k[y[i]]+=v[i]}return(k[0]/n[0]+k[1]/n[1])/2}
let boots=Array.from({length:1000},()=>{let ii=[];while(ii.length<y.length){let k=Math.floor(r()*y.length);for(let z=0;z<30&&ii.length<y.length;z++)ii.push((k+z)%y.length)}return ii});
for(let j=0;j<names.length;j++){let s=sizes[j],a=Array.from({length:2},()=>Array(s).fill(0));for(let x of tr)a[x.y][x.k[j]]++;let p=te.map(x=>{let k=x.k[j],u=(a[0][k]+4/s)/(sum(a[0])+4),v=(a[1][k]+4/s)/(sum(a[1])+4);return v/(u+v)});A(p.every(x=>Number.isFinite(x)&&x>0&&x<1),"prob");all.push({d:p.map(x=>+(x>.5)),p,trainSupport:a[0].filter((x,k)=>x+a[1][k]>0).length,unseen:te.filter(x=>a[0][x.k[j]]+a[1][x.k[j]]===0).length})}
let results=all.map((a,j)=>{const ok=a.d.map((v,i)=>+(v===y[i]));function compare(b){let diff=ok.map((v,i)=>v-+(all[b].d[i]===y[i])),bt=boots.map(ii=>ba(diff,ii)).filter(Number.isFinite).sort((a,b)=>a-b);return {delta:ba(diff,ix),lower:bt[Math.floor(bt.length*.05)],repairs:diff.filter(v=>v===1).length,harms:diff.filter(v=>v===-1).length,flips:a.d.filter((v,i)=>v!==all[b].d[i]).length}}return {name:names[j],ba:ba(ok,ix),nll:-sum(a.p.map((p,i)=>Math.log(y[i]?p:1-p)))/y.length,trainSupport:a.trainSupport,unseen:a.unseen,vsLAST:compare(0),vsFWD:compare(1),vsBACK:compare(2),vsCOUNT:compare(3),vsJOINT:compare(4),vsLAG:compare(6)}});out.push({lo,hi,n:y.length,train:tr.length,fwd:te.filter(x=>x.event[0]).length,back:te.filter(x=>x.event[1]).length,both:te.filter(x=>x.event[0]&&x.event[1]).length,sep:te.filter(x=>x.event[2]).length,discordant:te.filter(x=>x.event[0]!==x.event[1]).length,classes:[0,1].map(k=>y.filter(v=>v===k).length),results})}

return{fixtures,legal:legal.size,legalJoint:legalJoint.size,bothOverlap,fixtureSep,windows:out}}
if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(run(require("fs").readFileSync(process.argv[2],"utf8")),null,2));
