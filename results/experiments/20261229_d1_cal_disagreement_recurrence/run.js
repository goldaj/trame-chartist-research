function run(raw){
const A=(x,m)=>{if(!x)throw Error(m)};let h=0xcbf29ce484222325n;for(let i=0;i<raw.length;i++)h=((h^BigInt(raw.charCodeAt(i)))*0x100000001b3n)&0xffffffffffffffffn;A(h.toString(16)==="8bc16902c74ab2e0","hash");
const names=["LAST","COUNT8","LAG7","CLOSELOC","BODY","GAP","WICK","ACTIVITY","RANGE"],sizes=[2,18,4,6,4,4,4,4,4],sum=a=>a.reduce((x,y)=>x+y,0);function rng(seed){return()=>{seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return(seed>>>0)/4294967296}}
const rows=raw.trimEnd().split("\n").slice(1).map(l=>{let a=l.split(",");return {d:Date.parse(a[0].replace(" ","T")),o:Math.round(Number(a[1])*100),h:Math.round(Number(a[2])*100),l:Math.round(Number(a[3])*100),c:Math.round(Number(a[4])*100),v:Number(a[5])}});
A(rows.length===3653&&rows[0].d===Date.UTC(2012,0,1)&&rows.at(-1).d===Date.UTC(2021,11,31),"dates");A(rows.every((r,i)=>[r.o,r.h,r.l,r.c].every(x=>Number.isSafeInteger(x)&&x>0)&&Number.isFinite(r.v)&&r.v>=0&&r.h>=r.l&&r.h>=Math.max(r.o,r.c)&&r.l<=Math.min(r.o,r.c)&&(!i||r.d-rows[i-1].d===86400000)),"grid");
const med=a=>a.slice().sort((x,y)=>x-y)[3];
function feat(rs,i){let r=rs[i],p=rs[i-1],sign=+(r.c>p.c),bits=Array.from({length:8},(_,j)=>+(rs[i-7+j].c>rs[i-8+j].c)),body=+(r.c>r.o),range=r.h-r.l,loc=range===0?1:Math.min(2,Math.floor(3*(r.c-r.l)/range)),wick=+(r.h-Math.max(r.o,r.c)>Math.min(r.o,r.c)-r.l),hist=rs.slice(i-7,i);return [sign,9*sign+sum(bits),2*sign+bits[0],3*sign+loc,2*sign+body,2*sign+ +(r.o>p.c),2*body+wick,2*sign+ +(r.v>med(hist.map(z=>z.v))),2*sign+ +(range>med(hist.map(z=>z.h-z.l)))]}
let cases=[],prefix=0;for(let i=32;i<rows.length-1;i++){let v=feat(rows,i);A(v.every((x,j)=>Number.isInteger(x)&&x>=0&&x<sizes[j]),"code");if(i%31===0){A(JSON.stringify(feat(rows.slice(0,i+1),i))===JSON.stringify(v),"prefix");prefix++}cases.push({d:rows[i+1].d,y:+(rows[i+1].c>rows[i].c),v})}
function fit(tr,j){let size=sizes[j],n=[0,0],c=Array.from({length:2},()=>Array(size).fill(0));for(let z of tr){n[z.y]++;c[z.y][z.v[j]]++}A(c.every((a,y)=>sum(a)===n[y]),"mass");return c[0].map((x,k)=>+((c[1][k]+4/size)/(n[1]+4)>(x+4/size)/(n[0]+4)))}
function stats(y,a,b){let n=[0,0],tab=Array.from({length:2},()=>[0,0,0,0]);for(let i=0;i<y.length;i++){n[y[i]]++;tab[y[i]][2*+(a[i]===y[i])+ +(b[i]===y[i])]++}A(n.every(x=>x>0)&&tab.every((v,k)=>sum(v)===n[k]),"mass");let mean=(fn)=>sum(tab.map((v,k)=>fn(v,n[k])))/2;let baA=mean((v,n)=>(v[2]+v[3])/n),baB=mean((v,n)=>(v[1]+v[3])/n),oracle=1-mean((v,n)=>v[0]/n),excess=mean((v,n)=>(v[0]+v[1])*(v[0]+v[2])/(n*n)-v[0]/n);A(Math.abs(oracle-(baA+mean((v,n)=>v[1]/n)))<1e-12,"identity");return{n,tab,baA,baB,oracle,excess,disagreements:sum(tab.map(v=>v[1]+v[2])),repairs:sum(tab.map(v=>v[1])),harms:sum(tab.map(v=>v[2]))}}
let fixtures=0;for(let i=0;i<4;i++)for(let j=0;j<4;j++){let y=[0,1],a=[1-(i>>1),j>>1],b=[1-(i&1),j&1],s=stats(y,a,b);A(s.tab[0][i]===1&&s.tab[1][j]===1&&s.oracle===(+(i!==0)+ +(j!==0))/2,"fixture");fixtures++}

function clocks(a,b){
let last=-Infinity,by=[-Infinity,-Infinity],count=0,st=[];
for(let i=0;i<a.length;i++){let x=[+(i-last<=7),+(i-by[a[i]]<=7),i>=7?st[i-7][0]:0,count%2];st.push(x);if(a[i]!==b[i]){last=i;by[a[i]]=i;count++}}
return st}
for(let n=1;n<=10;n++)for(let m=0;m<2**n;m++){let a=Array.from({length:n},(_,i)=>i%2),b=a.map((v,i)=>v^((m>>i)&1)),s=clocks(a,b);for(let i=0;i<n;i++){let k=i-1;while(k>=0&&a[k]===b[k])k--;A(s[i][0]===+(k>=0&&i-k<=7),"age");let j=i-1;while(j>=0&&(a[j]===b[j]||a[j]!==a[i]))j--;A(s[i][1]===+(j>=0&&i-j<=7),"same");A(JSON.stringify(clocks(a.slice(0,i+1),b.slice(0,i+1)).at(-1))===JSON.stringify(s[i]),"time prefix");fixtures++}}
let windows=[];for(let lo=2015;lo<=2020;lo++){const hi=lo===2020?2022:lo+1,bound=Date.UTC(lo-1,0,1),start=Date.UTC(lo,0,1),end=Date.UTC(hi,0,1),tr=cases.filter(x=>x.d<bound),cal=cases.filter(x=>x.d>=bound&&x.d<start),te=cases.filter(x=>x.d>=start&&x.d<end);A(tr.at(-1).d<cal[0].d&&cal.at(-1).d<te[0].d,"split");let fitters=names.map((_,j)=>fit(tr,j)),pred=(s)=>fitters.map((f,j)=>s.map(z=>f[z.v[j]])),ca=pred(cal),ta=pred(te),yc=cal.map(z=>z.y),yt=te.map(z=>z.y),pairs=names.map((name,j)=>({name,cal:stats(yc,ca[0],ca[j]),test:stats(yt,ta[0],ta[j])}));
let n=yt.length,cls=[yt.filter(x=>x===0).length,yt.filter(x=>x===1).length],rd=rng(20261229+lo),ix=yt.map((_,i)=>i),boots=Array.from({length:1000},()=>{let ii=[];while(ii.length<n){let k=Math.floor(rd()*n);for(let j=0;j<30&&ii.length<n;j++)ii.push((k+j)%n)}let ns=[0,0],a=new Float64Array(n);for(let i of ii){a[i]++;ns[yt[i]]++}A(ns.every(x=>x>0),"nonexistent class");for(let i=0;i<n;i++)a[i]/=2*ns[yt[i]];return a});
let ba=v=>v.reduce((a,x,i)=>a+x/(2*cls[yt[i]]),0);
function compare(a,b){let dd=a.map((v,i)=>+(v===yt[i])- +(b[i]===yt[i])),pos=ix.filter(i=>dd[i]===1),neg=ix.filter(i=>dd[i]===-1);let bt=boots.map(w=>{let s=0;for(let i of pos)s+=w[i];for(let i of neg)s-=w[i];return s}).sort((a,b)=>a-b);return{delta:ba(dd),lower:bt[50],repairs:pos.length,harms:neg.length,flips:pos.length+neg.length}}
let nc=[yc.filter(x=>x===0).length,yc.filter(x=>x===1).length],routers=[];
for(let j=1;j<names.length;j++){
  let all=pred(tr.concat(cal,te)),s=clocks(all[0],all[j]),offset=tr.length,ct=s.slice(offset,offset+cal.length),tt=s.slice(offset+cal.length);
  let cells=Array.from({length:5},()=>Array.from({length:4},()=>({n:0,total:0})));
  for(let i=0;i<yc.length;i++)if(ca[0][i]!==ca[j][i])for(let k=0;k<5;k++){let v=cells[k][2*ca[0][i]+(k===0?0:ct[i][k-1])];v.n++;v.total+=(ca[j][i]===yc[i]?1:-1)*nc[1-yc[i]]}
  let flags=cells.map((c)=>c.map(x=>x.n>=12&&x.total>0));flags.push(cells[1].map(x=>x.n>=12&&x.total<0));
  let d=flags.map((g,k)=>ta[0].map((v,i)=>g[2*v+(k===0?0:tt[i][k===5?0:k-1])]?ta[j][i]:v));
  let scores=d.map((v,k)=>({name:["POOL","FAST","SAME","LAG","PARITY","INVERSE"][k],ba:ba(v.map((x,i)=>+(x===yt[i]))),vsLAST:compare(v,ta[0]),vsDONOR:compare(v,ta[j]),vsPOOL:compare(v,d[0]),vsFAST:compare(v,d[1]),vsLAG:compare(v,d[3]),vsPARITY:compare(v,d[4]),activeStates:flags[k].filter(Boolean).length}));
  let dis=ix.filter(i=>ta[0][i]!==ta[j][i]);routers.push({donor:names[j],cells,flags,disagreeTest:dis.length,states: [1,2,3].map(k=>dis.filter(i=>tt[i][0]!==tt[i][k]).length),scores});
}
windows.push({lo,hi,train:tr.length,cal:cal.length,n,cls,pairs,routers})
}return{fixtures,prefix,windows}}
if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(run(require("fs").readFileSync(process.argv[2],"utf8")),null,2));
