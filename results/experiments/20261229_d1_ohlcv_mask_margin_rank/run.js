function run(raw){
const A=(x,m)=>{if(!x)throw Error(m)};let h=0xcbf29ce484222325n;for(let i=0;i<raw.length;i++)h=((h^BigInt(raw.charCodeAt(i)))*0x100000001b3n)&0xffffffffffffffffn;A(h.toString(16)==="8bc16902c74ab2e0","hash");
function cents(s){A(/^\d+(?:\.\d{1,2})?$/.test(s),"decimal");let [a,b=""]=s.split(".");return 100*Number(a)+Number((b+"00").slice(0,2))}
const rows=raw.trimEnd().split("\n").slice(1).map(l=>{let a=l.split(",");return {d:Date.parse(a[0].replace(" ","T")),o:cents(a[1]),h:cents(a[2]),l:cents(a[3]),c:cents(a[4]),v:Math.round(Number(a[5])*1e8)}});A(rows.length===3653&&rows[0].d===Date.UTC(2012,0,1)&&rows.at(-1).d===Date.UTC(2021,11,31),"dates");A(rows.every((r,i)=>Number.isSafeInteger(r.v)&&r.v>=0&&r.l>0&&r.l<=Math.min(r.o,r.c)&&Math.max(r.o,r.c)<=r.h&&(!i||r.d-rows[i-1].d===86400000)),"grid");

const sum=a=>a.reduce((x,y)=>x+y,0);function rng(seed){return()=>{seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return(seed>>>0)/4294967296}}

















const names=["LAST","COUNT","VOTE","GATE2","MARGIN","MARGIN-LAG","MARGIN-LOW","GATE2-RETARD"],sizes=[2,18,3,3,3,9,9,3,3,3,9,9];
function rank(v,a){return(a.filter(x=>x<v).length+.5*a.filter(x=>x===v).length)/a.length}
function band(p){return Math.min(2,Math.floor(3*p))}
function f(i,rs){let sign=j=>+(rs[j].c>rs[j-1].c),a=Array.from({length:8},(_,k)=>sign(i-7+k)),ohlcv=j=>{let range=r=>(r.h-r.l)/r.c,r=rs[j],hist=rs.slice(j-16,j),x=band(rank(range(r),hist.map(range))),v=band(rank(r.v,hist.map(t=>t.v))),l=band(r.h===r.l?.5:(r.c-r.l)/(r.h-r.l));return[x,v,l,3*x+v,3*x+l]};return[a[7],9*a[7]+sum(a),...ohlcv(i),...ohlcv(i-7)]}
let fixtures=0;for(let u of [0,.3333333333333333,.5,.6666666666666666,1]){A(band(u)>=0&&band(u)<=2,"band");fixtures++}A(rank(1,[1,1,1])===.5,"tie");A(rank(0,[1,1])===0&&rank(2,[1,1])===1,"rank");fixtures+=3;let z=Array.from({length:33},()=>({c:100,h:100,l:100,v:1}));A(JSON.stringify(f(32,z))===JSON.stringify([0,0,1,1,1,4,4,1,1,1,4,4]),"flat");fixtures++;
let cases=[],prefix=0;for(let i=32;i<rows.length-1;i++){let k=f(i,rows);if(i%31===0){A(JSON.stringify(k)===JSON.stringify(f(i,rows.slice(0,i+1))),"prefix");prefix++}cases.push({d:rows[i+1].d,y:+(rows[i+1].c>rows[i].c),k})}
function fit(tr){return sizes.map((sz,j)=>{let a=Array.from({length:2},()=>Array(sz).fill(0)),n=[0,0];for(let z of tr){a[z.y][z.k[j]]++;n[z.y]++}return Array.from({length:sz},(_,k)=>{let u=(a[0][k]+4/sz)/(n[0]+4),v=(a[1][k]+4/sz)/(n[1]+4);return v/(u+v)})})}

function qualifies(n,gs,min){return n>=12&&gs.filter(x=>x>0).length>=min&&sum(gs)>0}
for(let n of [11,12])for(let x of [-1,0,1])for(let y of [-1,0,1])for(let z of [-1,0,1])for(let k of [2,3]){A(qualifies(n,[x,y,z],k)===(n===12&&[x,y,z].filter(v=>v>0).length>=k&&x+y+z>0),"gate fixture");fixtures++}
let windows=[];for(let lo=2015;lo<=2020;lo++){let hi=lo===2020?2022:lo+1,bound=Date.UTC(lo-1,0,1),start=Date.UTC(lo,0,1),end=Date.UTC(hi,0,1),tr=cases.filter(x=>x.d<bound),cal=cases.filter(x=>x.d>=bound&&x.d<start),te=cases.filter(x=>x.d>=start&&x.d<end),fit0=fit(tr);A(tr.at(-1).d<cal[0].d&&cal.at(-1).d<te[0].d,"split");function encode(z){let q=fit0.map((v,j)=>v[z.k[j]]),p=q.map(v=>+(v>.5)),last=p[0],margin=(xs)=>sum(xs.map(v=>(last?-.5: .5)+(last?1:-1)*v))*-1/5;return{y:z.y,last,count:p[1],v:p.slice(2,7).filter(x=>x!==last).length,lag:p.slice(7,12).filter(x=>x!==last).length,m:margin(q.slice(2,7)),ml:margin(q.slice(7,12))}}
let c=cal.map(encode),bl=Array.from({length:3},(_,j)=>c.slice(Math.floor(j*c.length/3),Math.floor((j+1)*c.length/3)));function select(cl,min){let best=6,score=0;for(let k=1;k<=5;k++){let n=0,gs=bl.map(b=>{let ct=[0,0],g=0;for(let z of b)ct[z.y]++;A(ct.every(x=>x>0),"class");for(let z of b)if((cl<0||z.last===cl)&&z.v>=k){n++;g+=(z.last===z.y?-1:1)/ct[z.y]}return g});if(qualifies(n,gs,min)&&(sum(gs)>score||sum(gs)===score&&k>best)){score=sum(gs);best=k}}return best}
let g2=[select(0,2),select(1,2)],thresholds=[0,1].map(cl=>{let eligible=c.filter(z=>z.last===cl&&z.v>=g2[cl]),values=eligible.map(z=>z.m).sort((a,b)=>a-b),best={threshold:1,score:0,frac:0};for(let frac of [.25,.5,.75,1]){if(!values.length)continue;let threshold=values[Math.floor((1-frac)*(values.length-1))],n=0,gs=bl.map(b=>{let ct=[0,0],g=0;for(let z of b)ct[z.y]++;for(let z of b)if(z.last===cl&&z.v>=g2[cl]&&z.m>=threshold){n++;g+=(z.last===z.y?-1:1)/ct[z.y]}return g});if(qualifies(n,gs,2)&&(sum(gs)>best.score)){best={threshold,score:sum(gs),frac}}}return best});let all=names.map(()=>[]),active=names.map(()=>0),oracleMasks=[[],[],[]];for(let z of te.map(encode)){let m2=z.v>=g2[z.last],thr=thresholds[z.last].threshold,m3=m2&&z.m>=thr,ml=m2&&z.ml>=thr,low=m2&&z.m<=thr,lag=z.lag>=g2[z.last],ps=[z.last,z.count,z.v>=3?1-z.last:z.last,m2?1-z.last:z.last,m3?1-z.last:z.last,ml?1-z.last:z.last,low?1-z.last:z.last,lag?1-z.last:z.last];ps.forEach((v,j)=>{all[j].push(v);active[j]+=+(v!==z.last)});[m2,m3,z.v>0].forEach((m,j)=>oracleMasks[j].push(m))}

let y=te.map(z=>z.y),ix=y.map((_,i)=>i),rd=rng(20261229+lo);let boots=Array.from({length:1000},()=>{let ii=[];while(ii.length<y.length){let k=Math.floor(rd()*y.length);for(let j=0;j<30&&ii.length<y.length;j++)ii.push((k+j)%y.length)}return ii});
function ba(v,ii){let n=[0,0],k=[0,0];for(let i of ii){n[y[i]]++;k[y[i]]+=v[i]}return(k[0]/n[0]+k[1]/n[1])/2}
const results=all.map((d,j)=>{let ok=d.map((v,i)=>+(v===y[i]));function compare(b){let diff=ok.map((v,i)=>v-+(all[b][i]===y[i])),bt=boots.map(ii=>ba(diff,ii)).filter(Number.isFinite).sort((a,b)=>a-b);return{delta:ba(diff,ix),lower:bt[Math.floor(bt.length*.05)],repairs:diff.filter(v=>v===1).length,harms:diff.filter(v=>v===-1).length,flips:d.filter((v,i)=>v!==all[b][i]).length}}return{name:names[j],ba:ba(ok,ix),active:active[j],vsLAST:compare(0),vsCOUNT:compare(1),vsLAG:compare(5),vsVOTE:compare(2),vsGATE:compare(3)}});
let base=all[0].map((v,i)=>+(v===y[i])),oracles=oracleMasks.map(m=>({ba:ba(base.map((v,i)=>+(v||m[i])),ix),active:m.filter(Boolean).length,repairs:[0,1].map(k=>base.filter((v,i)=>!v&&m[i]&&y[i]===k).length)}));windows.push({lo,hi,n:y.length,train:tr.length,cal:cal.length,g2,thresholds,results,oracles})}
return{origins:cases.length,fixtures,prefix,windows}}
if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(run(require("fs").readFileSync(process.argv[2],"utf8")),null,2));
