function run(raw){
const A=(x,m)=>{if(!x)throw Error(m)};let h=0xcbf29ce484222325n;for(let i=0;i<raw.length;i++)h=((h^BigInt(raw.charCodeAt(i)))*0x100000001b3n)&0xffffffffffffffffn;A(h.toString(16)==="8bc16902c74ab2e0","hash");
function cents(s){A(/^\d+(?:\.\d{1,2})?$/.test(s),"decimal");let [a,b=""]=s.split(".");return 100*Number(a)+Number((b+"00").slice(0,2))}
const rows=raw.trimEnd().split("\n").slice(1).map(l=>{let a=l.split(",");return {d:Date.parse(a[0].replace(" ","T")),o:cents(a[1]),h:cents(a[2]),l:cents(a[3]),c:cents(a[4]),v:Math.round(Number(a[5])*1e8)}});A(rows.length===3653&&rows[0].d===Date.UTC(2012,0,1)&&rows.at(-1).d===Date.UTC(2021,11,31),"dates");A(rows.every((r,i)=>Number.isSafeInteger(r.v)&&r.v>=0&&r.l>0&&r.l<=Math.min(r.o,r.c)&&Math.max(r.o,r.c)<=r.h&&(!i||r.d-rows[i-1].d===86400000)),"grid");

const sum=a=>a.reduce((x,y)=>x+y,0);function rng(seed){return()=>{seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return(seed>>>0)/4294967296}}

















const names=["LAST","COUNT","RANGE","VOLUME","LOC","RV","RLOC","COMB","ROT"],sizes=[2,18,3,3,3,9,9,3,3,3,9,9];
function rank(v,a){return(a.filter(x=>x<v).length+.5*a.filter(x=>x===v).length)/a.length}
function band(p){return Math.min(2,Math.floor(3*p))}
function f(i,rs){let sign=j=>+(rs[j].c>rs[j-1].c),a=Array.from({length:8},(_,k)=>sign(i-7+k)),ohlcv=j=>{let range=r=>(r.h-r.l)/r.c,r=rs[j],hist=rs.slice(j-16,j),x=band(rank(range(r),hist.map(range))),v=band(rank(r.v,hist.map(t=>t.v))),l=band(r.h===r.l?.5:(r.c-r.l)/(r.h-r.l));return[x,v,l,3*x+v,3*x+l]};return[a[7],9*a[7]+sum(a),...ohlcv(i),...ohlcv(i-7)]}
let fixtures=0;for(let u of [0,.3333333333333333,.5,.6666666666666666,1]){A(band(u)>=0&&band(u)<=2,"band");fixtures++}A(rank(1,[1,1,1])===.5,"tie");A(rank(0,[1,1])===0&&rank(2,[1,1])===1,"rank");fixtures+=3;let z=Array.from({length:33},()=>({c:100,h:100,l:100,v:1}));A(JSON.stringify(f(32,z))===JSON.stringify([0,0,1,1,1,4,4,1,1,1,4,4]),"flat");fixtures++;
let cases=[],prefix=0;for(let i=32;i<rows.length-1;i++){let k=f(i,rows);if(i%31===0){A(JSON.stringify(k)===JSON.stringify(f(i,rows.slice(0,i+1))),"prefix");prefix++}cases.push({d:rows[i+1].d,y:+(rows[i+1].c>rows[i].c),k})}
function fit(tr){return sizes.map((sz,j)=>{let a=Array.from({length:2},()=>Array(sz).fill(0)),n=[0,0];for(let z of tr){a[z.y][z.k[j]]++;n[z.y]++}return Array.from({length:sz},(_,k)=>{let u=(a[0][k]+4/sz)/(n[0]+4),v=(a[1][k]+4/sz)/(n[1]+4);return v/(u+v)})})}
let windows=[];for(let lo=2015;lo<=2020;lo++){let hi=lo===2020?2022:lo+1,start=Date.UTC(lo,0,1),end=Date.UTC(hi,0,1),tr=cases.filter(x=>x.d<start),te=cases.filter(x=>x.d>=start&&x.d<end),fit0=fit(tr);A(tr.at(-1).d<te[0].d,"split");let all=names.map(()=>[]);for(let z of te){let p=fit0.map((v,j)=>v[z.k[j]]);let ps=[...p.slice(0,7),sum(p.slice(2,7))/5,sum(p.slice(7,12))/5];ps.forEach((v,j)=>all[j].push(+(v>.5)))}
let y=te.map(z=>z.y),ix=y.map((_,i)=>i),rd=rng(20261229+lo);let boots=Array.from({length:1000},()=>{let ii=[];while(ii.length<y.length){let k=Math.floor(rd()*y.length);for(let j=0;j<30&&ii.length<y.length;j++)ii.push((k+j)%y.length)}return ii});
function ba(v,ii){let n=[0,0],k=[0,0];for(let i of ii){n[y[i]]++;k[y[i]]+=v[i]}return(k[0]/n[0]+k[1]/n[1])/2}
const results=all.map((d,j)=>{let ok=d.map((v,i)=>+(v===y[i]));function compare(b){let diff=ok.map((v,i)=>v-+(all[b][i]===y[i])),bt=boots.map(ii=>ba(diff,ii)).filter(Number.isFinite).sort((a,b)=>a-b);return{delta:ba(diff,ix),lower:bt[Math.floor(bt.length*.05)],repairs:diff.filter(v=>v===1).length,harms:diff.filter(v=>v===-1).length,flips:d.filter((v,i)=>v!==all[b][i]).length}}return{name:names[j],ba:ba(ok,ix),vsLAST:compare(0),vsCOUNT:compare(1),vsROT:compare(8)}});
let base=all[0].map((v,i)=>+(v===y[i])),cnt=base.map((v,i)=>+(v||all[1][i]===y[i])),union=base.map((v,i)=>+(v||all.slice(2,7).some(a=>a[i]===y[i]))),full=cnt.map((v,i)=>+(v||union[i]));windows.push({lo,hi,n:y.length,train:tr.length,results,oracle:{count:ba(cnt,ix),ohlcv:ba(union,ix),full:ba(full,ix),newRepairs:full.filter((v,i)=>v&&!cnt[i]).length,baseErrors:base.filter(v=>!v).length}})}
return{origins:cases.length,fixtures,prefix,windows}}
if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(run(require("fs").readFileSync(process.argv[2],"utf8")),null,2));