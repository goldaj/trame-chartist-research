function run(raw){
const A=(x,m)=>{if(!x)throw Error(m)};let h=0xcbf29ce484222325n;for(let i=0;i<raw.length;i++)h=((h^BigInt(raw.charCodeAt(i)))*0x100000001b3n)&0xffffffffffffffffn;A(h.toString(16)==="8bc16902c74ab2e0","hash");
function cents(s){A(/^\d+(?:\.\d{1,2})?$/.test(s),"decimal");let [a,b=""]=s.split(".");return 100*Number(a)+Number((b+"00").slice(0,2))}
const rows=raw.trimEnd().split("\n").slice(1).map(l=>{let a=l.split(",");return {d:Date.parse(a[0].replace(" ","T")),o:cents(a[1]),h:cents(a[2]),l:cents(a[3]),c:cents(a[4]),v:Math.round(Number(a[5])*1e8)}});A(rows.length===3653&&rows[0].d===Date.UTC(2012,0,1)&&rows.at(-1).d===Date.UTC(2021,11,31),"dates");A(rows.every((r,i)=>Number.isSafeInteger(r.v)&&r.v>=0&&r.l>0&&r.l<=Math.min(r.o,r.c)&&Math.max(r.o,r.c)<=r.h&&(!i||r.d-rows[i-1].d===86400000)),"grid");

const sum=a=>a.reduce((x,y)=>x+y,0);function rng(seed){return()=>{seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return(seed>>>0)/4294967296}}

















const names=["LAST","COUNT","VOTE","JOINT","MARGINAL","EUCLID","JOINT-LAG","JOINT-INVERSE","RANK-JOINT","RANK-MARG","RANK-EUCLID","RANK-LAG","RANK-INVERSE"],sizes=[2,18,3,3,3,9,9,3,3,3,9,9];
function rank(v,a){return(a.filter(x=>x<v).length+.5*a.filter(x=>x===v).length)/a.length}
function band(p){return Math.min(2,Math.floor(3*p))}
function continuous(j,rs){let range=r=>(r.h-r.l)/r.c,r=rs[j],hist=rs.slice(j-16,j);return[rank(range(r),hist.map(range)),rank(r.v,hist.map(t=>t.v)),r.h===r.l?.5:(r.c-r.l)/(r.h-r.l)]}
function f(i,rs){let sign=j=>+(rs[j].c>rs[j-1].c),a=Array.from({length:8},(_,k)=>sign(i-7+k)),ohlcv=j=>{let range=r=>(r.h-r.l)/r.c,r=rs[j],hist=rs.slice(j-16,j),x=band(rank(range(r),hist.map(range))),v=band(rank(r.v,hist.map(t=>t.v))),l=band(r.h===r.l?.5:(r.c-r.l)/(r.h-r.l));return[x,v,l,3*x+v,3*x+l]};return[a[7],9*a[7]+sum(a),...ohlcv(i),...ohlcv(i-7),...continuous(i,rs),...continuous(i-7,rs)]}
let fixtures=0;for(let u of [0,.3333333333333333,.5,.6666666666666666,1]){A(band(u)>=0&&band(u)<=2,"band");fixtures++}A(rank(1,[1,1,1])===.5,"tie");A(rank(0,[1,1])===0&&rank(2,[1,1])===1,"rank");fixtures+=3;let z=Array.from({length:33},()=>({c:100,h:100,l:100,v:1}));A(JSON.stringify(f(32,z))===JSON.stringify([0,0,1,1,1,4,4,1,1,1,4,4,.5,.5,.5,.5,.5,.5]),"flat");fixtures++;
let cases=[],prefix=0;for(let i=32;i<rows.length-1;i++){let k=f(i,rows);if(i%31===0){A(JSON.stringify(k)===JSON.stringify(f(i,rows.slice(0,i+1))),"prefix");prefix++}cases.push({d:rows[i+1].d,y:+(rows[i+1].c>rows[i].c),k})}
function fit(tr){return sizes.map((sz,j)=>{let a=Array.from({length:2},()=>Array(sz).fill(0)),n=[0,0];for(let z of tr){a[z.y][z.k[j]]++;n[z.y]++}return Array.from({length:sz},(_,k)=>{let u=(a[0][k]+4/sz)/(n[0]+4),v=(a[1][k]+4/sz)/(n[1]+4);return v/(u+v)})})}


function inv3(M){let a=M.map((r,i)=>[...r,...Array.from({length:3},(_,j)=>+(i===j))]);for(let i=0;i<3;i++){let p=i;for(let j=i+1;j<3;j++)if(Math.abs(a[j][i])>Math.abs(a[p][i]))p=j;[a[i],a[p]]=[a[p],a[i]];let v=a[i][i];A(Math.abs(v)>1e-10,"singular");a[i]=a[i].map(x=>x/v);for(let j=0;j<3;j++)if(j!==i){let q=a[j][i];a[j]=a[j].map((x,k)=>x-q*a[i][k])}}return a.map(r=>r.slice(3))}
function geometry(tr,start=2){let v=tr.map(z=>z.k.slice(start,start+3)),mu=Array.from({length:3},(_,i)=>sum(v.map(r=>r[i]))/v.length),sd=mu.map((m,i)=>Math.sqrt(sum(v.map(r=>(r[i]-m)**2))/v.length)||1),q=v.map(r=>r.map((x,i)=>(x-mu[i])/sd[i])),cov=mu.map((_,i)=>mu.map((_,j)=>sum(q.map(r=>r[i]*r[j]))/q.length+(i===j?.1:0))),inv=inv3(cov);return x=>{let u=x.map((v,i)=>(v-mu[i])/sd[i]);return[sum(u.map((v,i)=>v*sum(inv[i].map((a,j)=>a*u[j])))),Math.max(...u.map(Math.abs)),sum(u.map(v=>v*v))]}}
let g=inv3([[1,.9,0],[.9,1,0],[0,0,1]]);A(g[0][0]+2*g[0][1]+g[1][1]<g[0][0]-2*g[0][1]+g[1][1],"joint fixture");fixtures++;
let windows=[];for(let lo=2015;lo<=2020;lo++){let hi=lo===2020?2022:lo+1,bound=Date.UTC(lo-1,0,1),start=Date.UTC(lo,0,1),end=Date.UTC(hi,0,1),tr=cases.filter(x=>x.d<bound),cal=cases.filter(x=>x.d>=bound&&x.d<start),te=cases.filter(x=>x.d>=start&&x.d<end),fit0=fit(tr),geom=geometry(tr),cg=geometry(tr,12);A(tr.at(-1).d<cal[0].d&&cal.at(-1).d<te[0].d,"split");
function encode(z){let p=fit0.map((v,j)=>+(v[z.k[j]]>.5)),last=p[0];return{y:z.y,last,count:p[1],vote:p.slice(2,7).filter(x=>x!==last).length>=3?1-last:last,d:geom(z.k.slice(2,5)),lag:geom(z.k.slice(7,10)),cd:cg(z.k.slice(12,15)),clag:cg(z.k.slice(15,18))}}
let c=cal.map(encode),bl=Array.from({length:3},(_,j)=>c.slice(Math.floor(j*c.length/3),Math.floor((j+1)*c.length/3)));function select(j,field="d"){let best={threshold:1e100,score:0,frac:0};let vals=c.filter(z=>z.vote!==z.last).map(z=>z[field][j]).sort((a,b)=>a-b);for(let frac of [.25,.5,.75,1]){if(!vals.length)continue;let threshold=vals[Math.floor((1-frac)*(vals.length-1))],n=0,gs=bl.map(b=>{let ct=[0,0],g=0;for(let z of b)ct[z.y]++;A(ct.every(x=>x>0),"class");for(let z of b)if(z.vote!==z.last&&z.d[j]>=threshold){n++;g+=(z.last===z.y?-1:1)/ct[z.y]}return g});if(n>=12&&gs.filter(x=>x>0).length>=2&&sum(gs)>best.score)best={threshold,score:sum(gs),frac}}return best}
let thresholds=[0,1,2].map(j=>select(j)),cth=[0,1,2].map(j=>select(j,"cd")),all=names.map(()=>[]),active=names.map(()=>0),oracleMasks=[[],[],[],[]];for(let z of te.map(encode)){let m=z.vote!==z.last,j=z.d[0]>=thresholds[0].threshold,jl=z.lag[0]>=thresholds[0].threshold,cj=z.cd[0]>=cth[0].threshold,cl=z.clag[0]>=cth[0].threshold,ps=[z.last,z.count,z.vote,j?z.vote:z.last,z.d[1]>=thresholds[1].threshold?z.vote:z.last,z.d[2]>=thresholds[2].threshold?z.vote:z.last,jl?z.vote:z.last,thresholds[0].frac>0&&!j?z.vote:z.last,cj?z.vote:z.last,z.cd[1]>=cth[1].threshold?z.vote:z.last,z.cd[2]>=cth[2].threshold?z.vote:z.last,cl?z.vote:z.last,cth[0].frac>0&&!cj?z.vote:z.last];ps.forEach((v,i)=>{all[i].push(v);active[i]+=+(v!==z.last)});[m&&j,m&&z.d[1]>=thresholds[1].threshold,m,m&&cj].forEach((v,i)=>oracleMasks[i].push(v))}

let y=te.map(z=>z.y),ix=y.map((_,i)=>i),rd=rng(20261229+lo);let boots=Array.from({length:1000},()=>{let ii=[];while(ii.length<y.length){let k=Math.floor(rd()*y.length);for(let j=0;j<30&&ii.length<y.length;j++)ii.push((k+j)%y.length)}return ii});
function ba(v,ii){let n=[0,0],k=[0,0];for(let i of ii){n[y[i]]++;k[y[i]]+=v[i]}return(k[0]/n[0]+k[1]/n[1])/2}
const results=all.map((d,j)=>{let ok=d.map((v,i)=>+(v===y[i]));function compare(b){let diff=ok.map((v,i)=>v-+(all[b][i]===y[i])),bt=boots.map(ii=>ba(diff,ii)).filter(Number.isFinite).sort((a,b)=>a-b);return{delta:ba(diff,ix),lower:bt[Math.floor(bt.length*.05)],repairs:diff.filter(v=>v===1).length,harms:diff.filter(v=>v===-1).length,flips:d.filter((v,i)=>v!==all[b][i]).length}}return{name:names[j],ba:ba(ok,ix),active:active[j],vsLAST:compare(0),vsCOUNT:compare(1),vsLAG:compare(6),vsVOTE:compare(2),vsMARG:compare(4),vsEUCLID:compare(5),vsJOINT:compare(3),vsRankLag:compare(11),vsRankMarg:compare(9),vsRankEuclid:compare(10)}});
let base=all[0].map((v,i)=>+(v===y[i])),oracles=oracleMasks.map(m=>({ba:ba(base.map((v,i)=>+(v||m[i])),ix),active:m.filter(Boolean).length,repairs:[0,1].map(k=>base.filter((v,i)=>!v&&m[i]&&y[i]===k).length)}));windows.push({lo,hi,n:y.length,train:tr.length,cal:cal.length,thresholds,cth,results,oracles})}
return{origins:cases.length,fixtures,prefix,windows}}
if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(run(require("fs").readFileSync(process.argv[2],"utf8")),null,2));