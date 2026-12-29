function run(raw){
const A=(x,m)=>{if(!x)throw Error(m)};let h=0xcbf29ce484222325n;for(let i=0;i<raw.length;i++)h=((h^BigInt(raw.charCodeAt(i)))*0x100000001b3n)&0xffffffffffffffffn;A(h.toString(16)==="8bc16902c74ab2e0","hash");
function cents(s){A(/^\d+(?:\.\d{1,2})?$/.test(s),"decimal");let [a,b=""]=s.split(".");return 100*Number(a)+Number((b+"00").slice(0,2))}
const rows=raw.trimEnd().split("\n").slice(1).map(l=>{let a=l.split(",");return {d:Date.parse(a[0].replace(" ","T")),o:cents(a[1]),h:cents(a[2]),l:cents(a[3]),c:cents(a[4]),v:Math.round(Number(a[5])*1e8)}});A(rows.length===3653&&rows[0].d===Date.UTC(2012,0,1)&&rows.at(-1).d===Date.UTC(2021,11,31),"dates");A(rows.every((r,i)=>Number.isSafeInteger(r.v)&&r.v>=0&&r.l>0&&r.l<=Math.min(r.o,r.c)&&Math.max(r.o,r.c)<=r.h&&(!i||r.d-rows[i-1].d===86400000)),"grid");

const sum=a=>a.reduce((x,y)=>x+y,0);function rng(seed){return()=>{seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return(seed>>>0)/4294967296}}

















const names=["LAST","COUNT","LAST-LEN","LAST-BAG","LAST-ORDER","LAST-LEN-BAG","LAST-FULL","LAST-FULL-ROT","LAST-FULL-LAG"],sizes=[2,18,10,8,8,40,160,160,160];
function band(p){return Math.min(2,Math.floor(3*p))}
function rank(v,a){return(a.filter(x=>x<v).length+.5*a.filter(x=>x===v).length)/a.length}
function runs(a){let r=[];for(let i=0;i<a.length;i++){if(!i||a[i]!==a[i-1])r.push([i]);else r.at(-1).push(i)}return r}
function order(v){let s=0;for(let i=0;i<v.length;i++)for(let j=i+1;j<v.length;j++)s+=Math.sign(v[j]-v[i]);return Math.sign(s)+1}
function packet(a,v){let r=runs(a);if(r.length<3)return {len:0,bag:0,o:0,rot:0,run:[],qual:false};let ix=r.at(-2),w=ix.map(i=>v[i]),rw=w.slice(1).concat(w.slice(0,1));A(w.slice().sort().join()===rw.slice().sort().join(),"bag preservation");let len=Math.min(4,w.length);return {len,bag:1+band(sum(w)/(2*w.length)),o:1+order(w),rot:1+order(rw),run:ix,qual:true}}
function full(p){return 16*p.len+4*p.bag+p.o}
function f(i,rs){function get(t){let a=Array.from({length:12},(_,k)=>+(rs[t-11+k].c>rs[t-12+k].c)),v=Array.from({length:12},(_,k)=>{let j=t-11+k;return band(rank(rs[j].v,rs.slice(j-16,j).map(x=>x.v)))});return {a,p:packet(a,v)}}let {a,p}=get(i),last=a.at(-1),lag=get(i-7).p;return {k:[last,9*last+sum(a.slice(-8)),5*last+p.len,4*last+p.bag,4*last+p.o,20*last+4*p.len+p.bag,80*last+full(p),80*last+full({...p,o:p.rot}),80*last+full(lag)],p}}
let fixtures=0,distinct=0;for(let n=0;n<4096;n++){let a=Array.from({length:12},(_,i)=>(n>>i)&1),v=a.map((_,i)=>i%3),p=packet(a,v),r=runs(a);A(p.qual===(r.length>=3),"completed interior run");if(p.qual){A(p.run[0]>0&&p.run.at(-1)<11&&a[p.run[0]-1]!==a[p.run[0]]&&a[p.run.at(-1)+1]!==a[p.run.at(-1)],"both boundaries observed");distinct+=+(p.o!==p.rot)}fixtures++}
A(distinct>0,"order witness");
for(let n=0;n<81;n++){let v=Array.from({length:4},(_,i)=>Math.floor(n/3**i)%3),r=v.slice(1).concat(v.slice(0,1));A(v.slice().sort().join()===r.slice().sort().join(),"same content");fixtures++}
A(order([0,1,2])!==order([1,2,0]),"nontrivial order");fixtures++;
let cases=[],prefix=0;for(let i=35;i<rows.length-1;i++){let {k,p}=f(i,rows);A(k.every((v,p)=>v>=0&&v<sizes[p]),"alphabet");if(i%31===0){A(JSON.stringify(f(i,rows))===JSON.stringify(f(i,rows.slice(0,i+1))),"prefix");prefix++}cases.push({d:rows[i+1].d,y:+(rows[i+1].c>rows[i].c),k,p,group:p.qual?i-11+p.run.at(-1):-i-1})}
function fit(tr,j,w){let sz=sizes[j],a=Array.from({length:2},()=>Array(sz).fill(0)),n=[0,0];for(let i=0;i<tr.length;i++){let z=tr[i];a[z.y][z.k[j]]+=w[i];n[z.y]+=w[i]}return Array.from({length:sz},(_,k)=>{let u=(a[0][k]+4/sz)/(n[0]+4),v=(a[1][k]+4/sz)/(n[1]+4);return v/(u+v)})}
function weights(tr){let map=new Map;for(let z of tr)map.set(z.group,1+(map.get(z.group)||0));let seen=new Set,w0=[],w1=[],w2=[];for(let z of tr){w0.push(1);w1.push(1/map.get(z.group));w2.push(+(!seen.has(z.group)));seen.add(z.group)}A(Math.abs(sum(w1)-map.size)<1e-8&&sum(w2)===map.size,"episode mass");return{w:[w0,w1,w2],groups:map.size,multi:[...map.values()].filter(x=>x>1).length,max:Math.max(...map.values())}}
let tiny=weights([{group:1},{group:1},{group:2}]);A(tiny.w[1].join()==="0.5,0.5,1"&&tiny.w[2].join()==="1,0,1","fixture mass");fixtures++;
function normalized(tr,g){let n=[0,0],m=[0,0];for(let i=0;i<tr.length;i++){n[tr[i].y]++;m[tr[i].y]+=g.w[1][i]}A(n.every((v,i)=>v>0&&m[i]>0),"nonzero class");let w3=tr.map((z,i)=>g.w[1][i]*n[z.y]/m[z.y]),w4=tr.map(z=>m[z.y]/n[z.y]);for(let q=0;q<2;q++){A(Math.abs(sum(w3.map((v,i)=>tr[i].y===q?v:0))-n[q])<1e-8,"normalized class mass");A(Math.abs(sum(w4.map((v,i)=>tr[i].y===q?v:0))-m[q])<1e-8,"shrunk class mass")}return {...g,w:[g.w[0],g.w[1],w3,w4]}}
let toy=[{group:1,y:0},{group:1,y:0},{group:2,y:1},{group:3,y:1}];let wg=normalized(toy,weights(toy));A(wg.w[2].join()==="1,1,1,1"&&wg.w[3].join()==="0.5,0.5,1,1","mass equivalence");fixtures++;

const labels=["STATIC-ORIGIN","STATIC-EPISODE","ONLINE-ORIGIN","ONLINE-EPISODE","ONLINE-NORMALIZED","ONLINE-SHRINK"];
let windows=[];for(let lo=2015;lo<=2020;lo++){let hi=lo===2020?2022:lo+1,start=Date.UTC(lo,0,1),end=Date.UTC(hi,0,1),tr=cases.filter(x=>x.d<start),te=cases.filter(x=>x.d>=start&&x.d<end);A(tr.at(-1).d<te[0].d,"split");let g=normalized(tr,weights(tr)),nm=[],all=[],wc=g.w.map(w=>[sum(w.map((v,i)=>tr[i].y===0?v:0)),sum(w.map((v,i)=>tr[i].y===1?v:0))]);let cols=[0,6];for(let j of cols){for(let t=0;t<6;t++){nm.push(names[j]+"-"+labels[t]);all.push([])}}
let fixed=cols.map(j=>[fit(tr,j,g.w[0]),fit(tr,j,g.w[1])]),history=tr.slice(),updates=0,partial=0,flipFuture=0;
function online(hist,z){A(hist.at(-1).d<z.d,"future label");let g=normalized(hist,weights(hist));let out=cols.map(j=>g.w.map(w=>+(fit(hist,j,w)[z.k[j]]>.5)));return out}
for(let t=0;t<te.length;t++){let z=te[t],on=online(history,z);if(t%31===0){A(JSON.stringify(on)===JSON.stringify(online(history,{...z,y:1-z.y})),"target mutation");flipFuture++}partial+=+history.some(h=>h.group===z.group);
for(let fidx=0;fidx<cols.length;fidx++){let j=cols[fidx],p=6*fidx;all[p].push(+(fixed[fidx][0][z.k[j]]>.5));all[p+1].push(+(fixed[fidx][1][z.k[j]]>.5));on[fidx].forEach((v,k)=>all[p+2+k].push(v))}
history.push(z);updates++}
A(updates===te.length,"one feedback per label");
let y=te.map(z=>z.y),ix=y.map((_,i)=>i),rd=rng(20261229+lo);let boots=Array.from({length:1000},()=>{let ii=[];while(ii.length<y.length){let k=Math.floor(rd()*y.length);for(let j=0;j<30&&ii.length<y.length;j++)ii.push((k+j)%y.length)}return ii});
function ba(v,ii){let n=[0,0],k=[0,0];for(let i of ii){n[y[i]]++;k[y[i]]+=v[i]}return(k[0]/n[0]+k[1]/n[1])/2}
const results=all.map((d,j)=>{let ok=d.map((v,i)=>+(v===y[i]));function compare(b){let diff=ok.map((v,i)=>v-+(all[b][i]===y[i])),bt=boots.map(ii=>ba(diff,ii)).filter(Number.isFinite).sort((a,b)=>a-b);return{delta:ba(diff,ix),lower:bt[Math.floor(bt.length*.05)],repairs:diff.filter(v=>v===1).length,harms:diff.filter(v=>v===-1).length,repairsByClass:[0,1].map(q=>diff.filter((v,i)=>v===1&&y[i]===q).length),harmsByClass:[0,1].map(q=>diff.filter((v,i)=>v===-1&&y[i]===q).length),flips:d.filter((v,i)=>v!==all[b][i]).length}}return{name:nm[j],ba:ba(ok,ix),vsLAST:compare(0),vsSTATIC:compare(6*Math.floor(j/6)+(j%6===3||j%6===4?1:0)),vsLASTW:compare(j%6),vsONLINEORIGIN:compare(6*Math.floor(j/6)+2),vsONLINEEPISODE:compare(6*Math.floor(j/6)+3),vsONLINESHRINK:compare(6*Math.floor(j/6)+5)}});
windows.push({lo,hi,n:y.length,train:tr.length,updates,partial,flipFuture,groups:g.groups,multi:g.multi,max:g.max,weightsClass:wc,results})}

return{origins:cases.length,fixtures,prefix,windows}}
if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(run(require("fs").readFileSync(process.argv[2],"utf8")),null,2));
