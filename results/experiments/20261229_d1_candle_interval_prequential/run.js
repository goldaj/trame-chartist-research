function run(raw){
const A=(x,m)=>{if(!x)throw Error(m)};let h=0xcbf29ce484222325n;for(let i=0;i<raw.length;i++)h=((h^BigInt(raw.charCodeAt(i)))*0x100000001b3n)&0xffffffffffffffffn;A(h.toString(16)==="8bc16902c74ab2e0","hash");
function cents(s){A(/^\d+(?:\.\d{1,2})?$/.test(s),"decimal");let [a,b=""]=s.split(".");return 100*Number(a)+Number((b+"00").slice(0,2))}
const rows=raw.trimEnd().split("\n").slice(1).map(l=>{let a=l.split(",");return {d:Date.parse(a[0].replace(" ","T")),o:cents(a[1]),h:cents(a[2]),l:cents(a[3]),c:cents(a[4]),v:Math.round(Number(a[5])*1e8)}});A(rows.length===3653&&rows[0].d===Date.UTC(2012,0,1)&&rows.at(-1).d===Date.UTC(2021,11,31),"dates");A(rows.every((r,i)=>Number.isSafeInteger(r.v)&&r.v>=0&&r.l>0&&r.l<=Math.min(r.o,r.c)&&Math.max(r.o,r.c)<=r.h&&(!i||r.d-rows[i-1].d===86400000)),"grid");

const sum=a=>a.reduce((x,y)=>x+y,0);function rng(seed){return()=>{seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return(seed>>>0)/4294967296}}












// Seven mutually exclusive order types for two closed intervals A (older), B (newer).
function rel(a,b){if(b[1]<a[0])return 0;if(b[0]>a[1])return 1;if(a[0]===b[0]&&a[1]===b[1])return 6;if(b[0]>=a[0]&&b[1]<=a[1])return 2;if(b[0]<=a[0]&&b[1]>=a[1])return 3;return b[0]>a[0]?4:5}
const inverse=[1,0,3,2,5,4,6],reflect=[1,0,2,3,5,4,6],coarse=[0,0,1,1,2,2,3];
const R=r=>[r.l,r.h],B=r=>[Math.min(r.o,r.c),Math.max(r.o,r.c)];
let fixtures=0,different=0;
for(let a=0;a<6;a++)for(let b=a;b<6;b++)for(let c=0;c<6;c++)for(let d=c;d<6;d++){
 let u=[a,b],v=[c,d],k=rel(u,v);A(rel(v,u)===inverse[k],"inverse");A(rel([-b,-a],[-d,-c])===reflect[k],"reflection");A(rel(u.map(x=>2*x+3),v.map(x=>2*x+3))===k,"affine");fixtures++;different+=+(coarse[k]!==k);
}
A(fixtures===441,"fixture count");
const names=["LAST","COUNT8","RANGE","BODY","UNORIENTED","DISAGREE","LAG","JOINT"],sizes=[2,18,14,14,8,4,14,98];
const x=rows.slice(1).map((r,i)=>+(r.c>rows[i].c));
function key(rows,t){let s=+(rows[t].c>rows[t-1].c),a=rel(R(rows[t-1]),R(rows[t])),b=rel(B(rows[t-1]),B(rows[t])),l=rel(R(rows[t-2]),R(rows[t-1]));
let n=0;for(let i=t-7;i<=t;i++)n+=+(rows[i].c>rows[i-1].c);
return [s,9*s+n,7*s+a,7*s+b,4*s+coarse[a],2*s+(a!==b),7*s+l,49*s+7*a+b]}
let cases=[];for(let t=38;t<rows.length-1;t++){let k=key(rows,t);A(k.every((v,j)=>v>=0&&v<sizes[j]),"alphabet");if(t%97===0)A(JSON.stringify(key(rows.slice(0,t+1),t))===JSON.stringify(k),"causal prefix");cases.push({k,y:+(rows[t+1].c>rows[t].c),d:rows[t+1].d})}
const selected=[0,1,2,3,5,7], modes=["FIX","ONLINE","DELAY"];
function predictAndUpdate(train,test,j,mode){
 const s=sizes[j],a=Array.from({length:2},()=>Array(s).fill(0)),n=[0,0];function add(x){a[x.y][x.k[j]]++;n[x.y]++}
 train.forEach(add);let p=[],updates=0;
 for(let t=0;t<test.length;t++){if(mode==="DELAY"&&t>=2){add(test[t-2]);updates++}
 let k=test[t].k[j],u=(a[0][k]+4/s)/(n[0]+4),v=(a[1][k]+4/s)/(n[1]+4);p.push(v/(u+v));
 if(mode==="ONLINE"){add(test[t]);updates++}}
 return {p,d:p.map(v=>+(v>.5)),updates};
}
let out=[];for(let lo of [2015,2016,2017,2018,2019,2020]){let hi=lo===2020?2022:lo+1,tr=cases.filter(x=>x.d<Date.UTC(lo,0,1)),te=cases.filter(x=>x.d>=Date.UTC(lo,0,1)&&x.d<Date.UTC(hi,0,1)),y=te.map(x=>x.y),ix=y.map((_,i)=>i),r=rng(20261228+lo),all=[];
function ba(v,ii){let n=[0,0],k=[0,0];for(let i of ii){n[y[i]]++;k[y[i]]+=v[i]}return(k[0]/n[0]+k[1]/n[1])/2}
let boots=Array.from({length:1000},()=>{let ii=[];while(ii.length<y.length){let k=Math.floor(r()*y.length);for(let z=0;z<30&&ii.length<y.length;z++)ii.push((k+z)%y.length)}return ii});
for(let j of selected)for(let mode of modes){let a=predictAndUpdate(tr,te,j,mode);A(a.p.every(x=>Number.isFinite(x)&&x>0&&x<1),"prob");A(a.updates===(mode==="FIX"?0:mode==="ONLINE"?te.length:te.length-2),"update count");all.push({...a,name:names[j]+"-"+mode})}
let results=all.map((a,j)=>{const ok=a.d.map((v,i)=>+(v===y[i]));function compare(b){let diff=ok.map((v,i)=>v-+(all[b].d[i]===y[i])),bt=boots.map(ii=>ba(diff,ii)).filter(Number.isFinite).sort((a,b)=>a-b);return {delta:ba(diff,ix),lower:bt[Math.floor(bt.length*.05)],repairs:diff.filter(v=>v===1).length,harms:diff.filter(v=>v===-1).length,flips:a.d.filter((v,i)=>v!==all[b].d[i]).length}}let m=j%3,base=j-m;return {name:a.name,ba:ba(ok,ix),nll:-sum(a.p.map((p,i)=>Math.log(y[i]?p:1-p)))/y.length,updates:a.updates,vsLAST:compare(m),vsCOUNT:compare(3+m),vsFIX:compare(base),vsDELAY:compare(base+2)}});out.push({lo,hi,n:y.length,train:tr.length,classes:[0,1].map(k=>y.filter(v=>v===k).length),results})}
return{fixtures,different,windows:out}}
if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(run(require("fs").readFileSync(process.argv[2],"utf8")),null,2));