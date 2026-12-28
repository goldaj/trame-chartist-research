function run(raw){
const A=(x,m)=>{if(!x)throw Error(m)};let h=0xcbf29ce484222325n;for(let i=0;i<raw.length;i++)h=((h^BigInt(raw.charCodeAt(i)))*0x100000001b3n)&0xffffffffffffffffn;A(h.toString(16)==="8bc16902c74ab2e0","hash");
function cents(s){A(/^\d+(?:\.\d{1,2})?$/.test(s),"decimal");let [a,b=""]=s.split(".");return 100*Number(a)+Number((b+"00").slice(0,2))}
const rows=raw.trimEnd().split("\n").slice(1).map(l=>{let a=l.split(",");return {d:Date.parse(a[0].replace(" ","T")),o:cents(a[1]),h:cents(a[2]),l:cents(a[3]),c:cents(a[4]),v:Math.round(Number(a[5])*1e8)}});A(rows.length===3653&&rows[0].d===Date.UTC(2012,0,1)&&rows.at(-1).d===Date.UTC(2021,11,31),"dates");A(rows.every((r,i)=>Number.isSafeInteger(r.v)&&r.v>=0&&r.l>0&&r.l<=Math.min(r.o,r.c)&&Math.max(r.o,r.c)<=r.h&&(!i||r.d-rows[i-1].d===86400000)),"grid");

const sum=a=>a.reduce((x,y)=>x+y,0);function rng(seed){return()=>{seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return(seed>>>0)/4294967296}}








function bars(a,reverse=false){
 const n=a.length,p=Array(n).fill(-1),born=Array(n).fill(0),out=[];
 function root(i){while(p[i]!==i)i=p[i];return i}
 function join(i,j,v){let x=root(i),y=root(j);if(x===y)return;if(born[x]>born[y]||(born[x]===born[y]&&x>y)){let t=x;x=y;y=t}const d=v-born[y];A(d>=0,"negative");if(d>0)out.push(d);p[y]=x}
 const order=Array.from({length:n},(_,i)=>i).sort((i,j)=>a[i]-a[j]||(reverse?j-i:i-j));
 for(let i of order){p[i]=i;born[i]=a[i];if(i>0&&p[i-1]>=0)join(i,i-1,a[i]);if(i+1<n&&p[i+1]>=0)join(i,i+1,a[i])}
 return out.sort((x,y)=>x-y)
}
function area(a){let lv=[...new Set(a)].sort((x,y)=>x-y),s=0;for(let i=0;i<lv.length-1;i++){let k=a.filter((v,j)=>v<=lv[i]&&(!j||a[j-1]>lv[i])).length;A(k>=1,"components");s+=(k-1)*(lv[i+1]-lv[i])}return s}
function fields(a){let lo=bars(a),hi=bars(a.map(x=>-x)),range=Math.max(...a)-Math.min(...a),strong=b=>b.filter(v=>4*v>range).length,bucket=b=>!b.length?0:4*b.at(-1)<=range?1:2*b.at(-1)<=range?2:3;return{turn:4*lo.length+hi.length,strong:4*strong(lo)+strong(hi),max:4*bucket(lo)+bucket(hi),dom:Math.sign(sum(hi)-sum(lo))+1}}
function keys(a,b,l){let q=fields(a),r=fields(b);return[l,16*l+q.turn,16*l+q.strong,16*l+q.max,3*l+q.dom,16*l+r.strong]}
const names=["LAST","TURNS","STRONG","MAX","DOM","STRONG-LAG"],sizes=[2,32,32,32,6,32];
let fixtures=0,distinct=0,equalTies=0;
for(let v=0;v<15625;v++){let x=v,a=[];for(let i=0;i<6;i++){a.push(x%5);x=Math.floor(x/5)}let b=bars(a),r=bars(a,true),q=fields(a);A(JSON.stringify(b)===JSON.stringify(r),"tie order");A(sum(b)===area(a),"sweep area");A(sum(bars(a.map(x=>-x)))===area(a.map(x=>-x)),"sweep mirrored");A(JSON.stringify(q)===JSON.stringify(fields(a.map(x=>3*x+8))),"scale");A(JSON.stringify(q)===JSON.stringify(fields(a.slice().reverse())),"time reverse");let h=fields(a.map(x=>-x));A(q.turn===4*(h.turn%4)+Math.floor(h.turn/4)&&q.strong===4*(h.strong%4)+Math.floor(h.strong/4)&&q.max===4*(h.max%4)+Math.floor(h.max/4)&&q.dom+h.dom===2,"reflect");distinct+=q.turn!==q.strong;equalTies+=new Set(a).size<a.length;fixtures++}
const cases=[];for(let t=8;t<rows.length-1;t++){let a=rows.slice(t-7,t+1).map(x=>x.c),b=rows.slice(t-8,t).map(x=>x.c),k=keys(a,b,+(rows[t].c>rows[t-1].c));A(k.every((w,j)=>w>=0&&w<sizes[j]),"alphabet");cases.push({k,y:+(rows[t+1].c>rows[t].c),d:rows[t+1].d})}
let out=[];for(let lo of [2015,2016,2017,2018,2019,2020]){let hi=lo===2020?2022:lo+1,tr=cases.filter(x=>x.d<Date.UTC(lo,0,1)),te=cases.filter(x=>x.d>=Date.UTC(lo,0,1)&&x.d<Date.UTC(hi,0,1)),y=te.map(x=>x.y),ix=y.map((_,i)=>i),r=rng(20261228+lo),all=[];function ba(v,ii){let n=[0,0],k=[0,0];for(let i of ii){n[y[i]]++;k[y[i]]+=v[i]}return(k[0]/n[0]+k[1]/n[1])/2}
let boots=Array.from({length:1000},()=>{let ii=[];while(ii.length<y.length){let k=Math.floor(r()*y.length);for(let z=0;z<30&&ii.length<y.length;z++)ii.push((k+z)%y.length)}return ii});
for(let j=0;j<names.length;j++){let s=sizes[j],a=Array.from({length:2},()=>Array(s).fill(0));for(let x of tr)a[x.y][x.k[j]]++;let p=te.map(x=>{let k=x.k[j],u=(a[0][k]+4/s)/(sum(a[0])+4),v=(a[1][k]+4/s)/(sum(a[1])+4);return v/(u+v)});A(p.every(x=>Number.isFinite(x)&&x>0&&x<1),"prob");all.push({d:p.map(x=>+(x>.5)),p,trainSupport:a[0].filter((x,k)=>x+a[1][k]>0).length,unseen:te.filter(x=>a[0][x.k[j]]+a[1][x.k[j]]===0).length})}
let results=all.map((a,j)=>{const ok=a.d.map((v,i)=>+(v===y[i]));function compare(b){let diff=ok.map((v,i)=>v-+(all[b].d[i]===y[i])),bt=boots.map(ii=>ba(diff,ii)).filter(Number.isFinite).sort((a,b)=>a-b);return {delta:ba(diff,ix),lower:bt[Math.floor(bt.length*.05)],repairs:diff.filter(v=>v===1).length,harms:diff.filter(v=>v===-1).length,flips:a.d.filter((v,i)=>v!==all[b].d[i]).length}}return {name:names[j],ba:ba(ok,ix),nll:-sum(a.p.map((p,i)=>Math.log(y[i]?p:1-p)))/y.length,trainSupport:a.trainSupport,unseen:a.unseen,vsLAST:compare(0),vsTURNS:compare(1),vsLAG:compare(5)}});out.push({lo,hi,n:y.length,train:tr.length,classes:[0,1].map(k=>y.filter(v=>v===k).length),results})}
return{fixtures,distinct,equalTies,windows:out}}
if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(run(require("fs").readFileSync(process.argv[2],"utf8")),null,2));
