function run(raw){
const A=(x,m)=>{if(!x)throw Error(m)};let h=0xcbf29ce484222325n;for(let i=0;i<raw.length;i++)h=((h^BigInt(raw.charCodeAt(i)))*0x100000001b3n)&0xffffffffffffffffn;A(h.toString(16)==="8bc16902c74ab2e0","hash");
function cents(s){A(/^\d+(?:\.\d{1,2})?$/.test(s),"decimal");let [a,b=""]=s.split(".");return 100*Number(a)+Number((b+"00").slice(0,2))}
const rows=raw.trimEnd().split("\n").slice(1).map(l=>{let a=l.split(",");return {d:Date.parse(a[0].replace(" ","T")),o:cents(a[1]),h:cents(a[2]),l:cents(a[3]),c:cents(a[4]),v:Math.round(Number(a[5])*1e8)}});A(rows.length===3653&&rows[0].d===Date.UTC(2012,0,1)&&rows.at(-1).d===Date.UTC(2021,11,31),"dates");A(rows.every((r,i)=>Number.isSafeInteger(r.v)&&r.v>=0&&r.l>0&&r.l<=Math.min(r.o,r.c)&&Math.max(r.o,r.c)<=r.h&&(!i||r.d-rows[i-1].d===86400000)),"grid");

const sum=a=>a.reduce((x,y)=>x+y,0);function rng(seed){return()=>{seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return(seed>>>0)/4294967296}}






function rev(w){return ((w&1)<<3)|((w&2)<<1)|((w&4)>>1)|((w&8)>>3)}
function pop(x){return (x&1)+((x>>1)&1)+((x>>2)&1)+((x>>3)&1)}
function info(v){const w=v&15,ds=[],rs=[],cs=[];for(let i=1;i<=4;i++){let p=(v>>(4*i))&15;ds.push(pop(w^p));rs.push(pop(w^rev(p)));cs.push(4-ds[i-1])}const m=Math.min(...ds),k=ds.filter(x=>x===m).length,j=ds.indexOf(m);return {w,m,k,j,d0:ds[0],mr:Math.min(...rs),mc:Math.min(...cs)}}
function key(p){const l=p.w&1;return [l,p.w,5*l+p.m,4*l+p.k-1,4*l+p.j,20*l+4*p.m+p.k-1,20*l+4*p.m+p.j,5*l+p.d0,5*l+p.mr,5*l+p.mc]}
function vote(a,fall){let q=sum(a.map(v=>2*v-1));return q===0?fall:+(q>0)}
function emit(v){let w=v&15,l=w&1,d=[],y=[];for(let j=1;j<=4;j++){d.push(pop(w^((v>>(4*j))&15)));y.push((v>>(4*j-1))&1)}let mn=Math.min(...d),mx=Math.max(...d),abs=d.map(x=>Math.min(x,4-x)),am=Math.min(...abs),signed=y.flatMap((b,i)=>abs[i]!==am||d[i]===2?[]:[d[i]>2?1-b:b]);return [l,y[0],vote(y,l),vote(y.filter((_,i)=>d[i]===mn),l),vote(y.filter((_,i)=>d[i]===mx),l),vote(signed,l)]}

const names=["LAST","MIN","REVERSE-MIN","CLOSE","SIGNED"],sizes=[2,10,10,4,4];
function keys(v){let h=key(info(v)),a=emit(v);return [h[0],h[2],h[8],2*a[0]+a[3],2*a[0]+a[5]]}
function counts(xs,j){let s=sizes[j],a=Array.from({length:2},()=>Array(s).fill(0));for(let x of xs)a[x.y][x.k[j]]++;return a}
function probs(a,j,k){let s=sizes[j],u=(a[0][k]+4/s)/(sum(a[0])+4),v=(a[1][k]+4/s)/(sum(a[1])+4);return v/(u+v)}
function equal(a,b){return JSON.stringify(a)===JSON.stringify(b)}
let recomputes=0;
function replay(tr,te,j,mode){let a=counts(tr,j),hist=tr.slice(),start=0,out=[];for(let i=0;i<te.length;i++){if(i%50===0||i===te.length-1){A(equal(a,counts(hist.slice(start),j)),"count recompute");recomputes++}let x=te[i];out.push(probs(a,j,x.k[j]));if(mode!==0){a[x.y][x.k[j]]++;hist.push(x);if(mode===2){let z=hist[start++];a[z.y][z.k[j]]--;A(a[z.y][z.k[j]]>=0,"nonnegative")}}}return out}
let fixtures=0;for(let a=0;a<256;a++){let xs=Array.from({length:8},(_,i)=>({k:keys((a*97+i*12345)&((1<<20)-1)),y:(a>>i)&1})),tr=xs.slice(0,4),te=xs.slice(4),alt=te.map((x,i)=>({...x,y:i>=2?1-x.y:x.y}));for(let j=0;j<5;j++)for(let mode=0;mode<3;mode++){let p=replay(tr,te,j,mode),q=replay(tr,alt,j,mode);A(p.slice(0,3).every((v,i)=>v===q[i]),"future label leakage");fixtures++}}
const fixtureRecomputes=recomputes;recomputes=0;
const cases=[];let v=0;for(let t=1;t<rows.length-1;t++){v=((v<<1)|+(rows[t].c>rows[t-1].c))&((1<<20)-1);if(t<20)continue;cases.push({k:keys(v),y:+(rows[t+1].c>rows[t].c),d:rows[t+1].d})}
let out=[];for(let lo of [2015,2016,2017,2018,2019,2020]){let hi=lo===2020?2022:lo+1,tr=cases.filter(x=>x.d<Date.UTC(lo,0,1)),te=cases.filter(x=>x.d>=Date.UTC(lo,0,1)&&x.d<Date.UTC(hi,0,1)),P=[],arm=[];for(let j=0;j<5;j++){let p=[0,1,2].map(mode=>replay(tr,te,j,mode));A(p[0][0]===p[1][0]&&p[0][0]===p[2][0],"initial equality");for(let mode=0;mode<3;mode++){P.push(p[mode]);arm.push({j,mode,name:names[j]+"-"+["FIXED","CUMUL","ROLL"][mode]})}}let y=te.map(x=>x.y),ix=y.map((_,i)=>i),dec=P.map(p=>p.map(v=>+(v>.5)));let r=rng(20261228+lo);
function ba(v,ii){let n=[0,0],k=[0,0];for(let i of ii){n[y[i]]++;k[y[i]]+=v[i]}return(k[0]/n[0]+k[1]/n[1])/2}
let boots=Array.from({length:1000},()=>{let ii=[];while(ii.length<y.length){let k=Math.floor(r()*y.length);for(let z=0;z<30&&ii.length<y.length;z++)ii.push((k+z)%y.length)}return ii});
let results=arm.map((a,j)=>{let ok=dec[j].map((v,i)=>+(v===y[i]));function cmp(b){let diff=ok.map((v,i)=>v-+(dec[b][i]===y[i])),bt=boots.map(ii=>ba(diff,ii)).filter(Number.isFinite).sort((a,b)=>a-b);return {delta:ba(diff,ix),lower:bt[Math.floor(bt.length*.05)],repairs:diff.filter(v=>v===1).length,harms:diff.filter(v=>v===-1).length,flips:dec[j].filter((v,i)=>v!==dec[b][i]).length}}return {name:a.name,ba:ba(ok,ix),vsFixed:cmp(3*a.j),vsLASTsame:cmp(a.mode),vsLASTfixed:cmp(0)}});out.push({lo,hi,n:y.length,train:tr.length,classes:[0,1].map(k=>y.filter(v=>v===k).length),results})}
return {fixtures,fixtureRecomputes,recomputes,windows:out}}
if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(run(require("fs").readFileSync(process.argv[2],"utf8")),null,2));
