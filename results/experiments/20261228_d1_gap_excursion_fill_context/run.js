function run(raw){
const A=(x,m)=>{if(!x)throw Error(m)};let h=0xcbf29ce484222325n;for(let i=0;i<raw.length;i++)h=((h^BigInt(raw.charCodeAt(i)))*0x100000001b3n)&0xffffffffffffffffn;A(h.toString(16)==="8bc16902c74ab2e0","hash");
function cents(s){A(/^\d+(?:\.\d{1,2})?$/.test(s),"decimal");let [a,b=""]=s.split(".");return 100*Number(a)+Number((b+"00").slice(0,2))}
const rows=raw.trimEnd().split("\n").slice(1).map(l=>{let a=l.split(",");return {d:Date.parse(a[0].replace(" ","T")),o:cents(a[1]),h:cents(a[2]),l:cents(a[3]),c:cents(a[4]),v:Math.round(Number(a[5])*1e8)}});A(rows.length===3653&&rows[0].d===Date.UTC(2012,0,1)&&rows.at(-1).d===Date.UTC(2021,11,31),"dates");A(rows.every((r,i)=>Number.isSafeInteger(r.v)&&r.v>=0&&r.l>0&&r.l<=Math.min(r.o,r.c)&&Math.max(r.o,r.c)<=r.h&&(!i||r.d-rows[i-1].d===86400000)),"grid");

const sum=a=>a.reduce((x,y)=>x+y,0);function rng(seed){return()=>{seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return(seed>>>0)/4294967296}}











function event(a,b){let gap=Math.sign(a.o-b.c);let touch=gap>0?a.l<a.o:gap<0?a.h>a.o:false;let fill=gap>0?a.l<=b.c:gap<0?a.h>=b.c:false;let body=gap>0?a.c<a.o:gap<0?a.c>a.o:false;let closeFill=gap>0?a.c<=b.c:gap<0?a.c>=b.c:false;A(!fill||touch,"fill implies touch");A(!body||touch,"body implies touch");A(!closeFill||fill,"close fill implies fill");return [gap,touch,fill,body,closeFill]}
function key(a,b,p){let s=+(a.c>b.c),[g,t,f,o,cf]=event(a,b),[q,T,F]=event(b,p);let e=x=>g===0?0:1+ +x;let j=g===0?0:1+4* +t+2* +f+ +cf;return [s,3*s+(g+1),3*s+e(o),3*s+e(t),3*s+e(f),3*s+e(cf),9*s+j,3*s+(q===0?0:1+ +F)]}
let fixtures=0,legal=new Set(),ft=0,body=0,cl=0
for(let prev=0;prev<=6;prev++)for(let lo=0;lo<=6;lo++)for(let hi=lo;hi<=6;hi++)for(let op=lo;op<=hi;op++)for(let c=lo;c<=hi;c++){
 let a={o:op,c,l:lo,h:hi},b={c:prev},v=event(a,b);legal.add((v[0]===0?0:1+4*+v[1]+2*+v[2]+ +v[4]));fixtures++;ft+=+v[2];body+=+v[3];cl+=+v[4]
}
A(fixtures===2352,"fixture")
const names=["LAST","GAPSIGN","BODYCONTRA","EXCURSION","FILL","CLOSEFILL","JOINT","LAGFILL"],sizes=[2,6,6,6,6,6,18,6]
let cases=[];for(let t=38;t<rows.length-1;t++){let a=rows[t],b=rows[t-1],p=rows[t-2],k=key(a,b,p);A(k.every((v,j)=>v>=0&&v<sizes[j]),"alphabet")
 cases.push({k,y:+(rows[t+1].c>a.c),d:rows[t+1].d,gap:a.o!==b.c,event:event(a,b)})
}
let out=[];for(let lo of [2015,2016,2017,2018,2019,2020]){let hi=lo===2020?2022:lo+1,tr=cases.filter(x=>x.d<Date.UTC(lo,0,1)),te=cases.filter(x=>x.d>=Date.UTC(lo,0,1)&&x.d<Date.UTC(hi,0,1)),y=te.map(x=>x.y),ix=y.map((_,i)=>i),r=rng(20261228+lo),all=[];function ba(v,ii){let n=[0,0],k=[0,0];for(let i of ii){n[y[i]]++;k[y[i]]+=v[i]}return(k[0]/n[0]+k[1]/n[1])/2}
let boots=Array.from({length:1000},()=>{let ii=[];while(ii.length<y.length){let k=Math.floor(r()*y.length);for(let z=0;z<30&&ii.length<y.length;z++)ii.push((k+z)%y.length)}return ii});
for(let j=0;j<names.length;j++){let s=sizes[j],a=Array.from({length:2},()=>Array(s).fill(0));for(let x of tr)a[x.y][x.k[j]]++;let p=te.map(x=>{let k=x.k[j],u=(a[0][k]+4/s)/(sum(a[0])+4),v=(a[1][k]+4/s)/(sum(a[1])+4);return v/(u+v)});A(p.every(x=>Number.isFinite(x)&&x>0&&x<1),"prob");all.push({d:p.map(x=>+(x>.5)),p,trainSupport:a[0].filter((x,k)=>x+a[1][k]>0).length,unseen:te.filter(x=>a[0][x.k[j]]+a[1][x.k[j]]===0).length})}
let results=all.map((a,j)=>{const ok=a.d.map((v,i)=>+(v===y[i]));function compare(b){let diff=ok.map((v,i)=>v-+(all[b].d[i]===y[i])),bt=boots.map(ii=>ba(diff,ii)).filter(Number.isFinite).sort((a,b)=>a-b);return {delta:ba(diff,ix),lower:bt[Math.floor(bt.length*.05)],repairs:diff.filter(v=>v===1).length,harms:diff.filter(v=>v===-1).length,flips:a.d.filter((v,i)=>v!==all[b].d[i]).length}}return {name:names[j],ba:ba(ok,ix),nll:-sum(a.p.map((p,i)=>Math.log(y[i]?p:1-p)))/y.length,trainSupport:a.trainSupport,unseen:a.unseen,vsLAST:compare(0),vsGAP:compare(1),vsBODY:compare(2),vsEXCURSION:compare(3),vsCLOSEFILL:compare(5),vsLAG:compare(7)}});out.push({lo,hi,n:y.length,train:tr.length,gap:te.filter(x=>x.gap).length,excursion:te.filter(x=>x.event[1]).length,fill:te.filter(x=>x.event[2]).length,body:te.filter(x=>x.event[3]).length,closeFill:te.filter(x=>x.event[4]).length,fill_without_close:te.filter(x=>x.event[2]&&!x.event[4]).length,classes:[0,1].map(k=>y.filter(v=>v===k).length),results})}

return{fixtures,legal:legal.size,fixtureFills:ft,fixtureBodies:body,fixtureCloseFill:cl,windows:out}}
if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(run(require("fs").readFileSync(process.argv[2],"utf8")),null,2));
