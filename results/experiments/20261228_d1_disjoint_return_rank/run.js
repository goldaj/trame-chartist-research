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
const names=["LAST","COUNT","COUNT-LAST","SIGNED-RANK","ABS-RANK","FIRST-RANK","NEAR","FAR","JOINT"],sizes=[2,5,10,14,14,14,6,6,98];
let fixtures=0,distinct=0,ties=0;
const ratios=[[8,10],[9,10],[10,10],[11,10],[12,10]];
for(let v=0;v<625;v++){let x=v,a=[];for(let i=0;i<4;i++){a.push(ratios[x%5]);x=Math.floor(x/5)}for(let l=0;l<=1;l++){let k=keys(a,l);A(k.every((w,j)=>w>=0&&w<sizes[j]),"alphabet");A(JSON.stringify(k)===JSON.stringify(keys(a.map(x=>x.map(y=>2*y)),l)),"scale");let f=keys(a.slice().reverse(),l);A(f[1]===k[1]&&f[3]===k[5],"reverse");A(k[3]%7===a.slice(0,3).map(x=>ratioCmp(a[3],x)).reduce((z,x)=>z+x+1,0),"rank"); distinct+=+(k[3]!==k[5]);ties+=+(a.slice(0,3).some(x=>ratioCmp(a[3],x)===0));fixtures++;}}
const cases=[];for(let t=8;t<rows.length-1;t++){let a=[];for(let u=t-6;u<=t;u+=2)a.push([rows[u].c,rows[u-2].c]);cases.push({k:keys(a,+(rows[t].c>rows[t-1].c)),y:+(rows[t+1].c>rows[t].c),d:rows[t+1].d})}
let out=[];for(let lo of [2015,2016,2017,2018,2019,2020]){let hi=lo===2020?2022:lo+1,tr=cases.filter(x=>x.d<Date.UTC(lo,0,1)),te=cases.filter(x=>x.d>=Date.UTC(lo,0,1)&&x.d<Date.UTC(hi,0,1));let y=te.map(x=>x.y),ix=y.map((_,i)=>i),r=rng(20261228+lo),all=[];function ba(v,ii){let n=[0,0],k=[0,0];for(let i of ii){n[y[i]]++;k[y[i]]+=v[i]}return(k[0]/n[0]+k[1]/n[1])/2}
let boots=Array.from({length:1000},()=>{let ii=[];while(ii.length<y.length){let k=Math.floor(r()*y.length);for(let z=0;z<30&&ii.length<y.length;z++)ii.push((k+z)%y.length)}return ii});
for(let j=0;j<names.length;j++){let s=sizes[j],a=Array.from({length:2},()=>Array(s).fill(0));for(let x of tr)a[x.y][x.k[j]]++;let p=te.map(x=>{let k=x.k[j],u=(a[0][k]+4/s)/(sum(a[0])+4),v=(a[1][k]+4/s)/(sum(a[1])+4);return v/(u+v)});A(p.every(x=>Number.isFinite(x)&&x>0&&x<1),"prob");all.push({d:p.map(x=>+(x>.5)),p,trainSupport:a[0].filter((x,k)=>x+a[1][k]>0).length,unseen:te.filter(x=>a[0][x.k[j]]+a[1][x.k[j]]===0).length})}
let results=all.map((a,j)=>{const ok=a.d.map((v,i)=>+(v===y[i]));function cmp(b){let diff=ok.map((v,i)=>v-+(all[b].d[i]===y[i])),bt=boots.map(ii=>ba(diff,ii)).filter(Number.isFinite).sort((a,b)=>a-b);return {delta:ba(diff,ix),lower:bt[Math.floor(bt.length*.05)],repairs:diff.filter(v=>v===1).length,harms:diff.filter(v=>v===-1).length,flips:a.d.filter((v,i)=>v!==all[b].d[i]).length}}return {name:names[j],ba:ba(ok,ix),nll:-sum(a.p.map((p,i)=>Math.log(y[i]?p:1-p)))/y.length,trainSupport:a.trainSupport,unseen:a.unseen,vsLAST:cmp(0),vsCOUNTLAST:cmp(2),vsFIRST:cmp(5),vsSIGNED:cmp(3)}});out.push({lo,hi,n:y.length,train:tr.length,classes:[0,1].map(k=>y.filter(v=>v===k).length),results})}
return {fixtures,distinct,ties,windows:out}}
if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(run(require("fs").readFileSync(process.argv[2],"utf8")),null,2));
