function run(raw){
const A=(x,m)=>{if(!x)throw Error(m)};let h=0xcbf29ce484222325n;for(let i=0;i<raw.length;i++)h=((h^BigInt(raw.charCodeAt(i)))*0x100000001b3n)&0xffffffffffffffffn;A(h.toString(16)==="8bc16902c74ab2e0","hash");
function cents(s){A(/^\d+(?:\.\d{1,2})?$/.test(s),"decimal");let [a,b=""]=s.split(".");return 100*Number(a)+Number((b+"00").slice(0,2))}
const rows=raw.trimEnd().split("\n").slice(1).map(l=>{let a=l.split(",");return {d:Date.parse(a[0].replace(" ","T")),o:cents(a[1]),h:cents(a[2]),l:cents(a[3]),c:cents(a[4]),v:Math.round(Number(a[5])*1e8)}});A(rows.length===3653&&rows[0].d===Date.UTC(2012,0,1)&&rows.at(-1).d===Date.UTC(2021,11,31),"dates");A(rows.every((r,i)=>Number.isSafeInteger(r.v)&&r.v>=0&&r.l>0&&r.l<=Math.min(r.o,r.c)&&Math.max(r.o,r.c)<=r.h&&(!i||r.d-rows[i-1].d===86400000)),"grid");

const sum=a=>a.reduce((x,y)=>x+y,0);function rng(seed){return()=>{seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return(seed>>>0)/4294967296}}







function sign(a,b){return a>b?1:a<b?-1:0}
function ratioCmp(a,b){return sign(BigInt(a[0])*BigInt(b[1]),BigInt(b[0])*BigInt(a[1]))}
function absCmp(a,b){return sign(BigInt(Math.abs(a[0]-a[1]))*BigInt(b[1]),BigInt(Math.abs(b[0]-b[1]))*BigInt(a[1]))}
function keys(a,l){
 let q=a.map(x=>+(x[0]>x[1])),cs=q.reduce((x,y)=>x+y,0),last=a[3];
 let ord=a.slice(0,3).map(x=>ratioCmp(last,x)),mag=a.slice(0,3).map(x=>absCmp(last,x));
 let signedRank=ord.reduce((x,y)=>x+(y+1),0),absRank=mag.reduce((x,y)=>x+(y+1),0);
 let firstRank=a.slice(1).map(x=>ratioCmp(a[0],x)).reduce((x,y)=>x+y+1,0);
 let near=ord[2]+1,far=ord[0]+1;
 return [l,cs,5*l+cs,7*l+signedRank,7*l+absRank,7*l+firstRank,3*l+near,3*l+far,49*l+7*signedRank+absRank]
}

function Aset(x){return new Set(x.map(a=>a.join(",")))}
const pair=[[[2,0],[2,1],[2,2],[1,1],[0,0]],[[0,0],[0,1],[0,2],[1,1],[2,0]],[[2,0],[1,1],[0,0]]];
const sets=pair.map(p=>{let s=new Set();for(let x of p)for(let y of p)for(let z of p)s.add(7*(x[0]+y[0]+z[0])+x[1]+y[1]+z[1]);return s});
const legal=new Set([...sets.flatMap(s=>[...s])]);let w=Array(49).fill(0);for(let s of sets)for(let k of s)w[k]+=1/(3*s.size);A(Math.abs(sum(w)-1)<1e-12&&[...legal].every(k=>w[k]>0),"weight");
const ratios=Array.from({length:7},(_,i)=>[7+i,10]),seen=new Set();let fixtures=0;for(let i=0;i<7**4;i++){let x=i,a=[];for(let j=0;j<4;j++){a.push(ratios[x%7]);x=Math.floor(x/7)}let k=keys(a,0)[8];A(legal.has(k),"legal");seen.add(k);fixtures++}
A(seen.size===legal.size&&[...legal].every(k=>seen.has(k)),"constructive completeness");
// Weight by sign of newest block chosen uniformly, then distinct reachable rank pair.
let weights=[Array(98).fill(1/98),Array.from({length:98},(_,k)=>legal.has(k%49)?1/(2*legal.size):0),Array.from({length:98},(_,k)=>w[k%49]/2)];
let cases=[];for(let t=8;t<rows.length-1;t++){let a=[];for(let u=t-6;u<=t;u+=2)a.push([rows[u].c,rows[u-2].c]);let k=keys(a,+(rows[t].c>rows[t-1].c));A(legal.has(k[8]%49),"market legal");cases.push({k:k[8],last:k[0],y:+(rows[t+1].c>rows[t].c),d:rows[t+1].d})}
let out=[];for(let lo of [2015,2016,2017,2018,2019,2020]){let hi=lo===2020?2022:lo+1,tr=cases.filter(x=>x.d<Date.UTC(lo,0,1)),te=cases.filter(x=>x.d>=Date.UTC(lo,0,1)&&x.d<Date.UTC(hi,0,1)),y=te.map(x=>x.y),ix=y.map((_,i)=>i),r=rng(20261228+lo);let counts=Array.from({length:2},()=>Array(98).fill(0)),lc=Array.from({length:2},()=>Array(2).fill(0));for(let x of tr){counts[x.y][x.k]++;lc[x.y][x.last]++}function pr(a,k,w){let u=(a[0][k]+4*w[k])/(sum(a[0])+4),v=(a[1][k]+4*w[k])/(sum(a[1])+4);return v/(u+v)}
let P=[te.map(x=>pr(lc,x.last,[.5,.5])),...weights.map(w=>te.map(x=>pr(counts,x.k,w)))];A(P.every(a=>a.every(x=>Number.isFinite(x)&&x>0&&x<1)),"finite");let ds=P.map(a=>a.map(x=>+(x>.5)));function ba(v,ii){let n=[0,0],k=[0,0];for(let i of ii){n[y[i]]++;k[y[i]]+=v[i]}return(k[0]/n[0]+k[1]/n[1])/2}
let boots=Array.from({length:1000},()=>{let ii=[];while(ii.length<y.length){let k=Math.floor(r()*y.length);for(let z=0;z<30&&ii.length<y.length;z++)ii.push((k+z)%y.length)}return ii});
let results=ds.map((d,j)=>{const ok=d.map((v,i)=>+(v===y[i]));function cmp(b){let diff=ok.map((v,i)=>v-+(ds[b][i]===y[i])),bt=boots.map(ii=>ba(diff,ii)).filter(Number.isFinite).sort((a,b)=>a-b);return{delta:ba(diff,ix),lower:bt[Math.floor(bt.length*.05)],repairs:diff.filter(v=>v===1).length,harms:diff.filter(v=>v===-1).length,flips:d.filter((v,i)=>v!==ds[b][i]).length}}return {name:["LAST","NOMINAL","LEGAL","REGIME-MASS"][j],ba:ba(ok,ix),nll:-sum(P[j].map((p,i)=>Math.log(y[i]?p:1-p)))/y.length,vsLAST:cmp(0),vsNominal:cmp(1),probChanged:P[j].filter((x,i)=>x!==P[1][i]).length}});out.push({lo,n:y.length,train:tr.length,trainUsed:counts[0].filter((a,i)=>a+counts[1][i]>0).length,results})}
return {fixtures,regimeSizes:sets.map(x=>x.size),legalPairs:legal.size,legalAlphabet:2*legal.size,nominalMassOnImpossible:(98-2*legal.size)/98,windows:out}}
if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(run(require("fs").readFileSync(process.argv[2],"utf8")),null,2));
