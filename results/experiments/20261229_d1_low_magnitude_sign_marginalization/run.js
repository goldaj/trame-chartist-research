function run(raw){
const A=(x,m)=>{if(!x)throw Error(m)};let h=0xcbf29ce484222325n;for(let i=0;i<raw.length;i++)h=((h^BigInt(raw.charCodeAt(i)))*0x100000001b3n)&0xffffffffffffffffn;A(h.toString(16)==="8bc16902c74ab2e0","hash");
function cents(s){A(/^\d+(?:\.\d{1,2})?$/.test(s),"decimal");let [a,b=""]=s.split(".");return 100*Number(a)+Number((b+"00").slice(0,2))}
const rows=raw.trimEnd().split("\n").slice(1).map(l=>{let a=l.split(",");return {d:Date.parse(a[0].replace(" ","T")),o:cents(a[1]),h:cents(a[2]),l:cents(a[3]),c:cents(a[4]),v:Math.round(Number(a[5])*1e8)}});A(rows.length===3653&&rows[0].d===Date.UTC(2012,0,1)&&rows.at(-1).d===Date.UTC(2021,11,31),"dates");A(rows.every((r,i)=>Number.isSafeInteger(r.v)&&r.v>=0&&r.l>0&&r.l<=Math.min(r.o,r.c)&&Math.max(r.o,r.c)<=r.h&&(!i||r.d-rows[i-1].d===86400000)),"grid");

const sum=a=>a.reduce((x,y)=>x+y,0);function rng(seed){return()=>{seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return(seed>>>0)/4294967296}}














const names=["LAST","COUNT8","WORD8","MARG-LOW1","MARG-OLD1","MARG-LOW2","MARG-OLD2","COUNT-LOW1","COUNT-OLD1","COUNT-LOW2","COUNT-OLD2"];
function pop(x){let n=0;while(x){n+=x&1;x>>>=1}return n}
function feature(i,rs){
 let w=[],mag=[];for(let j=i-7;j<=i;j++){let delta=rs[j].c-rs[j-1].c;w.push(+(delta>0));mag.push(Math.abs(delta)/rs[j-1].c)}
 let word=sum(w.map((v,j)=>v<<j)),last=w[7],rank=Array.from({length:7},(_,j)=>j).sort((a,b)=>mag[a]-mag[b]||a-b);
 let masks=[1<<rank[0],1,(1<<rank[0])|(1<<rank[1]),3];
 return {word,last,count:9*last+sum(w),masks,known:masks.map(m=>word&~m),counts:masks.map(m=>9*last+pop(word&~m))}
}
function compatible(w,m){let out=[];for(let j=0;j<256;j++)if((j&~m)===(w&~m))out.push(j);return out}
let fixtures=0;for(let w=0;w<256;w++)for(let m of Array.from({length:7},(_,j)=>1<<j).concat([3,5,12,48,96])){
 let a=compatible(w,m),b=compatible(w^m,m);A(a.length===2**pop(m)&&a.every(x=>(x>>7)===(w>>7))&&JSON.stringify(a)===JSON.stringify(b),"completion");fixtures++;
}
let cases=[],prefix=0;for(let i=20;i<rows.length-1;i++){let k=feature(i,rows);if(i%31===0){A(JSON.stringify(k)===JSON.stringify(feature(i,rows.slice(0,i+1))),"prefix");prefix++}cases.push({d:rows[i+1].d,y:+(rows[i+1].c>rows[i].c),k})}
function fit(tr,f,sz){let a=Array.from({length:2},()=>Array(sz).fill(4/sz)),n=[4,4];for(let z of tr){a[z.y][f(z.k)]++;n[z.y]++}return a.map((v,y)=>v.map(x=>x/n[y]))}
function prob(p,k){return p[1][k]/(p[0][k]+p[1][k])}
function marginal(p,word,mask){let ids=compatible(word,mask),u=sum(ids.map(i=>p[0][i])),v=sum(ids.map(i=>p[1][i]));return v/(u+v)}
let out=[];
for(let lo=2015;lo<=2020;lo++){let hi=lo===2020?2022:lo+1,bound=Date.UTC(lo-1,0,1),start=Date.UTC(lo,0,1),end=Date.UTC(hi,0,1);let tr=cases.filter(x=>x.d<bound),te=cases.filter(x=>x.d>=start&&x.d<end);let y=te.map(z=>z.y),ix=y.map((_,i)=>i),rd=rng(20261229+lo);
let last=fit(tr,k=>k.last,2),cnt=fit(tr,k=>k.count,18),word=fit(tr,k=>k.word,256),cs=[0,1,2,3].map(j=>fit(tr,k=>k.counts[j],18));
let all=te.map(z=>{let k=z.k;return [prob(last,k.last),prob(cnt,k.count),prob(word,k.word),...k.masks.map(m=>marginal(word,k.word,m)),...cs.map((p,j)=>prob(p,k.counts[j]))].map(p=>+(p>.5))});
let boots=Array.from({length:1000},()=>{let ii=[];while(ii.length<y.length){let k=Math.floor(rd()*y.length);for(let j=0;j<30&&ii.length<y.length;j++)ii.push((k+j)%y.length)}return ii});
function ba(v,ii){let n=[0,0],k=[0,0];for(let i of ii){n[y[i]]++;k[y[i]]+=v[i]}return(k[0]/n[0]+k[1]/n[1])/2}
const results=names.map((name,j)=>{let d=all.map(v=>v[j]),ok=d.map((v,i)=>+(v===y[i]));function compare(b){let diff=ok.map((v,i)=>v-+(all[i][b]===y[i])),bt=boots.map(ii=>ba(diff,ii)).filter(Number.isFinite).sort((a,b)=>a-b);return{delta:ba(diff,ix),lower:bt[Math.floor(bt.length*.05)],repairs:diff.filter(v=>v===1).length,harms:diff.filter(v=>v===-1).length,flips:d.filter((v,i)=>v!==all[i][b]).length}}return{name,ba:ba(ok,ix),vsLAST:compare(0),vsCOUNT:compare(1),vsWORD:compare(2),vsOLD:compare(j===3||j===4?4:j===5||j===6?6:j===7||j===8?8:j===9||j===10?10:2)}});
out.push({lo,hi,n:y.length,train:tr.length,maskDiff:te.filter(z=>z.k.masks[0]!==1).length,mask2Diff:te.filter(z=>z.k.masks[2]!==3).length,results})}return {origins:cases.length,fixtures,prefix,windows:out}}
if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(run(require("fs").readFileSync(process.argv[2],"utf8")),null,2));
