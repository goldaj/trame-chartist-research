function run(raw){
const A=(x,m)=>{if(!x)throw Error(m)};let h=0xcbf29ce484222325n;for(let i=0;i<raw.length;i++)h=((h^BigInt(raw.charCodeAt(i)))*0x100000001b3n)&0xffffffffffffffffn;A(h.toString(16)==="8bc16902c74ab2e0","hash");
function cents(s){A(/^\d+(?:\.\d{1,2})?$/.test(s),"decimal");let [a,b=""]=s.split(".");return 100*Number(a)+Number((b+"00").slice(0,2))}
const rows=raw.trimEnd().split("\n").slice(1).map(l=>{let a=l.split(",");return {d:Date.parse(a[0].replace(" ","T")),o:cents(a[1]),h:cents(a[2]),l:cents(a[3]),c:cents(a[4]),v:Math.round(Number(a[5])*1e8)}});A(rows.length===3653&&rows[0].d===Date.UTC(2012,0,1)&&rows.at(-1).d===Date.UTC(2021,11,31),"dates");A(rows.every((r,i)=>Number.isSafeInteger(r.v)&&r.v>=0&&r.l>0&&r.l<=Math.min(r.o,r.c)&&Math.max(r.o,r.c)<=r.h&&(!i||r.d-rows[i-1].d===86400000)),"grid");

const sum=a=>a.reduce((x,y)=>x+y,0);function rng(seed){return()=>{seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return(seed>>>0)/4294967296}}











function cmp(x,y){return +(x>y)}
function loc(a){return [2*a.c-a.h-a.l, a.h-a.l]}
function drift(a,b){let [n,d]=loc(a),[m,e]=loc(b);if(d===0){n=0;d=1}if(e===0){m=0;e=1}return +(BigInt(n)*BigInt(e)>BigInt(m)*BigInt(d))}
function key(a,b,p){let s=cmp(a.c,b.c),m=cmp(a.h+a.l,b.h+b.l),k=drift(a,b),l=drift(b,p),x=+(2*a.c>a.h+a.l),y=+(2*b.c>b.h+b.l);return [s,2*s+m,2*s+k,2*s+x,4*s+2*m+k,4*s+2*x+y,2*s+l,2*s+(a.c>b.h||a.c<b.l?1:0)]}
let fixtures=0,legal=new Set()
for(let lo=0;lo<=4;lo++)for(let hi=lo;hi<=4;hi++)for(let c=lo;c<=hi;c++)for(let l=0;l<=4;l++)for(let h=l;h<=4;h++)for(let d=l;d<=h;d++){
 let a={l:lo,h:hi,c},b={l,h,c:d},f=key(a,b,b),g=key({l:3*lo+7,h:3*hi+7,c:3*c+7},{l:3*l+7,h:3*h+7,c:3*d+7},{l:3*l+7,h:3*h+7,c:3*d+7});A(f.join()===g.join(),"affine");legal.add(f[4]);fixtures++
}
A(fixtures===1225,"fixture")
const names=["LAST","MIDSHIFT","RELPOSDRIFT","CURRENTLOC","JOINT","LOC2","LAGDRIFT","OUTSIDE"],sizes=[2,4,4,4,8,8,4,4]
let cases=[];for(let t=38;t<rows.length-1;t++){let a=rows[t],b=rows[t-1],p=rows[t-2],k=key(a,b,p);A(k.every((v,j)=>v>=0&&v<sizes[j]),"alphabet")
 cases.push({k,y:+(rows[t+1].c>a.c),d:rows[t+1].d,flat:a.h===a.l||b.h===b.l})
}
let out=[];for(let lo of [2015,2016,2017,2018,2019,2020]){let hi=lo===2020?2022:lo+1,tr=cases.filter(x=>x.d<Date.UTC(lo,0,1)),te=cases.filter(x=>x.d>=Date.UTC(lo,0,1)&&x.d<Date.UTC(hi,0,1)),y=te.map(x=>x.y),ix=y.map((_,i)=>i),r=rng(20261228+lo),all=[];function ba(v,ii){let n=[0,0],k=[0,0];for(let i of ii){n[y[i]]++;k[y[i]]+=v[i]}return(k[0]/n[0]+k[1]/n[1])/2}
let boots=Array.from({length:1000},()=>{let ii=[];while(ii.length<y.length){let k=Math.floor(r()*y.length);for(let z=0;z<30&&ii.length<y.length;z++)ii.push((k+z)%y.length)}return ii});
for(let j=0;j<names.length;j++){let s=sizes[j],a=Array.from({length:2},()=>Array(s).fill(0));for(let x of tr)a[x.y][x.k[j]]++;let p=te.map(x=>{let k=x.k[j],u=(a[0][k]+4/s)/(sum(a[0])+4),v=(a[1][k]+4/s)/(sum(a[1])+4);return v/(u+v)});A(p.every(x=>Number.isFinite(x)&&x>0&&x<1),"prob");all.push({d:p.map(x=>+(x>.5)),p,trainSupport:a[0].filter((x,k)=>x+a[1][k]>0).length,unseen:te.filter(x=>a[0][x.k[j]]+a[1][x.k[j]]===0).length})}
let results=all.map((a,j)=>{const ok=a.d.map((v,i)=>+(v===y[i]));function compare(b){let diff=ok.map((v,i)=>v-+(all[b].d[i]===y[i])),bt=boots.map(ii=>ba(diff,ii)).filter(Number.isFinite).sort((a,b)=>a-b);return {delta:ba(diff,ix),lower:bt[Math.floor(bt.length*.05)],repairs:diff.filter(v=>v===1).length,harms:diff.filter(v=>v===-1).length,flips:a.d.filter((v,i)=>v!==all[b].d[i]).length}}return {name:names[j],ba:ba(ok,ix),nll:-sum(a.p.map((p,i)=>Math.log(y[i]?p:1-p)))/y.length,trainSupport:a.trainSupport,unseen:a.unseen,vsLAST:compare(0),vsMID:compare(1),vsDRIFT:compare(2),vsLOC:compare(5),vsLAG:compare(6)}});out.push({lo,hi,n:y.length,train:tr.length,midDriftDisagree:te.filter(x=>x.k[1]%2!==x.k[2]%2).length,jointLocDisagree:te.filter(x=>x.k[4]%4!==x.k[5]%4).length,flat:te.filter(x=>x.flat).length,classes:[0,1].map(k=>y.filter(v=>v===k).length),results})}

return{fixtures,legal:legal.size,windows:out}}
if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(run(require("fs").readFileSync(process.argv[2],"utf8")),null,2));
