function run(raw){
const A=(x,m)=>{if(!x)throw Error(m)};let h=0xcbf29ce484222325n;for(let i=0;i<raw.length;i++)h=((h^BigInt(raw.charCodeAt(i)))*0x100000001b3n)&0xffffffffffffffffn;A(h.toString(16)==="8bc16902c74ab2e0","hash");
const names=["LAST","COUNT8","SUM-CERT","RUN-CERT","ABS-FLUX","SIGNED-FLUX","ABS-PAIR","SIGNED-PAIR","JOINT","ROT-FLUX","LAG7-FLUX","REV-FLUX","END-AMP","MID-AMP","SIGNED-AMP","FLUX-AMPMAG","AMP-PAIR","ROT-AMP","LAG-AMP","REV-AMP"],sizes=[2,18,8,8,10,10,18,18,18,10,10,10,10,10,10,18,18,10,10,10];
const rows=raw.trimEnd().split("\n").slice(1).map(l=>{let a=l.split(",");return {d:Date.parse(a[0].replace(" ","T")),c:Math.round(Number(a[4])*100)}});
A(rows.length===3653&&rows[0].d===Date.UTC(2012,0,1)&&rows.at(-1).d===Date.UTC(2021,11,31),"dates");A(rows.every((r,i)=>Number.isSafeInteger(r.c)&&r.c>0&&(!i||r.d-rows[i-1].d===86400000)),"grid");
const sum=x=>x.reduce((a,b)=>a+b,0),eq=(a,b)=>JSON.stringify(a)===JSON.stringify(b);function bucket(a,b){A(Number.isSafeInteger(3*a)&&Number.isSafeInteger(2*b)&&a>=0&&a<=b,"safe ratio");return b===0?3:3*a<b?0:3*a>2*b?2:1}
function sg3(a){return 1+Math.sign(a)}
function compare(a,b){return a<b?0:a>b?2:1}
const masks=Array.from({length:256},(_,i)=>i).filter(m=>Array.from({length:8},(_,j)=>(m>>j)&1).reduce((a,b)=>a+b,0)===3);
function stats(v,m){
 let p=0,n=0,mp=0,mn=0,z=0;
 for(let i=0;i<8;i++){let s=(m>>i)&1?Math.sign(v[i]):0;z+=s;p=s===1?p+1:0;n=s===-1?n+1:0;mp=Math.max(mp,p);mn=Math.max(mn,n)}
 return [1+Math.sign(z),1+Math.sign(mp-mn)];
}
function shape(v){
 let a=v.map(Math.abs),sorted=a.slice().sort((x,y)=>y-x),lim=sorted[2],must=0,can=0;
 for(let i=0;i<8;i++){if(a[i]>lim)must|=1<<i;if(a[i]>=lim)can|=1<<i}
 const feasible=masks.filter(m=>(m&must)===must&&(m&can)===m);A(feasible.length>0,"feasible");
 const first=a.map((_,i)=>i).sort((i,j)=>a[j]-a[i]||i-j).slice(0,3).reduce((m,j)=>m|(1<<j),0),last=a.map((_,i)=>i).sort((i,j)=>a[j]-a[i]||j-i).slice(0,3).reduce((m,j)=>m|(1<<j),0);
 A(feasible.includes(first)&&feasible.includes(last),"witnesses");
 const f=stats(v,first),l=stats(v,last),s=feasible.map(m=>stats(v,m));
 const k=[0,1].map(j=>s.every(x=>x[j]===s[0][j])?s[0][j]:3);
 return [f[0],l[0],k[0],f[1],l[1],k[1],feasible.length];
}
// Insertion/removal rank imbalance in the common seven days, midpoint ties.
function flux(v,abs=false){
 A(v.length===9,"window");
 let w=abs?v.map(Math.abs):v;
 let middle=w.slice(1,8),rk=x=>sum(middle.map(y=>2*+(y<x)+ +(y===x)));
 let old=rk(w[0]),neo=rk(w[8]),d=neo-old;
 let cmp=(x,y)=>Math.sign(x-y);
 let concord=a=>{let c=0;for(let i=0;i<a.length;i++)for(let j=i+1;j<a.length;j++)c+=cmp(a[j],a[i]);return c};
 A(concord(w.slice(1))-concord(w.slice(0,8))===neo+old-14,"boundary concordance");
 const b=x=>x<-4?0:x<0?1:x===0?2:x<=4?3:4;
 const q=x=>x<5?0:x>9?2:1;
 return [b(d),3*q(old)+q(neo),d,old,neo]
}
function amp(v){let a=Math.abs(v[0]),b=Math.abs(v[8]),d=b-a,z=a+b,m=sum(v.slice(1,8).map(Math.abs)),s=v[8]-v[0];A(Number.isSafeInteger(3*(a+b+m))&&Number.isSafeInteger(3*s),"amp safe");function code(d,z){return d===0?2:d<0?(3*-d>z?0:1):(3*d>z?4:3)};return [code(d,z),code(d,m+z),code(s,z),z===0?0:Math.min(2,Math.floor(3*Math.abs(d)/z)),sg3(d)]}
A(flux([1,2,2,2,2,2,2,2,3],true)[2]===flux([1,2,2,2,2,2,2,2,100],true)[2]&&amp([1,2,2,2,2,2,2,2,3])[3]!==amp([1,2,2,2,2,2,2,2,100])[3],"same rank distinct magnitude")
let fixtures=0,disagree=0,changed=0,expired=0,incoming=0,both=0;
for(let i=0;i<19683;i++){
 let z=i,v=Array.from({length:9},()=>{let x=z%3-1;z=Math.floor(z/3);return x});
 const a=flux(v,true),b=flux(v),c=flux(v.map(x=>-x)),r=flux(v.slice().reverse(),true);
 A(eq(a,flux(v.map(x=>7*x),true))&&eq(b,flux(v.map(x=>7*x))),"scale");
 A(eq(a,flux(v.map(x=>-x),true))&&c[2]===-b[2]&&c[3]===14-b[3],"negation");
 A(r[2]===-a[2]&&r[3]===a[4]&&r[4]===a[3],"reversal");
 let u=amp(v),ur=amp(v.slice().reverse()),um=amp(v.map(x=>-x));A(eq(u,amp(v.map(x=>7*x))),"amp scale"); A(ur.slice(0,3).every((x,j)=>x===4-u[j])&&ur[3]===u[3]&&ur[4]===2-u[4],"amp reverse"); A(um[0]===u[0]&&um[1]===u[1]&&um[2]===4-u[2]&&um[3]===u[3],"amp mirror");
 disagree+=+(a[0]!==b[0]); changed+=+(a[2]!==0);expired+=+(a[2]<0);incoming+=+(a[2]>0);both+=+(a[2]===0);fixtures++;
}
const ret=(rs,i)=>{let diff=rs[i].c-rs[i-1].c,q=Math.round(Math.abs(diff)*1e6/rs[i-1].c);return Math.sign(diff)*Math.max(diff===0?0:1,q)};
function feat(rs,i){let v=Array.from({length:9},(_,j)=>ret(rs,i-8+j)),s=+(rs[i].c>rs[i-1].c),n=v.slice(1).filter(x=>x>0).length,a=shape(v.slice(1)),f=flux(v,true),g=flux(v),rot=flux(v.slice(1).concat(v[0]),true),lag=flux(Array.from({length:9},(_,j)=>ret(rs,i-15+j)),true),rev=flux(v.slice().reverse(),true),u=amp(v),ar=amp(v.slice(1).concat(v[0])),al=amp(Array.from({length:9},(_,j)=>ret(rs,i-15+j))),av=amp(v.slice().reverse());return [s,9*s+n,4*s+a[2],4*s+a[5],5*s+f[0],5*s+g[0],9*s+f[1],9*s+g[1],9*s+3*sg3(f[2])+sg3(g[2]),5*s+rot[0],5*s+lag[0],5*s+rev[0],5*s+u[0],5*s+u[1],5*s+u[2],9*s+3*sg3(f[2])+u[3],9*s+3*sg3(f[2])+u[4],5*s+ar[0],5*s+al[0],5*s+av[0]]}
let cases=[],prefix=0;for(let i=32;i<rows.length-1;i++){let v=feat(rows,i);A(v.every((x,j)=>Number.isInteger(x)&&x>=0&&x<sizes[j]),"code");if(i%31===0){A(eq(feat(rows.slice(0,i+1),i),v),"prefix");prefix++}cases.push({d:rows[i+1].d,y:+(rows[i+1].c>rows[i].c),v})}
function rng(seed){return()=>{seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return(seed>>>0)/4294967296}}
function fit(tr,j){let n=[0,0],c=Array.from({length:2},()=>Array(sizes[j]).fill(0));for(let z of tr){n[z.y]++;c[z.y][z.v[j]]++}A(c.every((a,y)=>sum(a)===n[y]),"mass");return {c,v:c[0].map((x,k)=>+((c[1][k]+4/sizes[j])/(n[1]+4)>(x+4/sizes[j])/(n[0]+4)))}}
let windows=[];for(let lo=2015;lo<=2020;lo++){const hi=lo===2020?2022:lo+1,bound=Date.UTC(lo-1,0,1),start=Date.UTC(lo,0,1),end=Date.UTC(hi,0,1),tr=cases.filter(x=>x.d<bound),cal=cases.filter(x=>x.d>=bound&&x.d<start),te=cases.filter(x=>x.d>=start&&x.d<end);A(tr.at(-1).d<cal[0].d&&cal.at(-1).d<te[0].d,"split");let fitters=names.map((_,j)=>fit(tr,j)),cf=names.map((_,j)=>fit(cal,j)),y=te.map(z=>z.y),n=y.length,cls=[y.filter(x=>x===0).length,y.filter(x=>x===1).length],rd=rng(20261229+lo),ix=y.map((_,i)=>i),boots=Array.from({length:1000},()=>{let ii=[];while(ii.length<n){let k=Math.floor(rd()*n);for(let j=0;j<30&&ii.length<n;j++)ii.push((k+j)%n)}let ns=[0,0],a=new Float64Array(n);for(let i of ii){a[i]++;ns[y[i]]++}A(ns.every(x=>x>0),"nonexistent class");for(let i=0;i<n;i++)a[i]/=2*ns[y[i]];return a});
let ba=d=>d.reduce((a,x,i)=>a+x/(2*cls[y[i]]),0),score=d=>ba(d.map((v,i)=>+(v===y[i])));
function cmp(a,b){let dd=a.map((v,i)=>+(v===y[i])- +(b[i]===y[i])),pos=ix.filter(i=>dd[i]===1),neg=ix.filter(i=>dd[i]===-1);let bt=boots.map(w=>{let s=0;for(let i of pos)s+=w[i];for(let i of neg)s-=w[i];return s}).sort((a,b)=>a-b);return{delta:ba(dd),lower:bt[50],repairs:pos.length,harms:neg.length,flips:pos.length+neg.length,byClass:[0,1].map(k=>({R:pos.filter(i=>y[i]===k).length,D:neg.filter(i=>y[i]===k).length}))}}
function support(j,k,c){return c.c[0][k]>=5&&c.c[1][k]>=5}
let ta=names.map((_,j)=>te.map(z=>j<2||support(j,z.v[j],fitters[j])?fitters[j].v[z.v[j]]:fitters[0].v[z.v[0]]));
let results=names.map((name,j)=>{if(j<2)return{name,ba:score(ta[j])};let cells=new Map();for(let i=0;i<n;i++){let k=te[i].v[j],a=cells.get(k)||[0,0,0];a[y[i]]++;a[2]+=+(ta[0][i]===y[i])/(2*cls[y[i]]);cells.set(k,a)}let oracle=0,restricted=0,covered=0,coveredDual=0;for(let [k,c] of cells){let best=Math.max(c[0]/(2*cls[0]),c[1]/(2*cls[1]));oracle+=best;let ok=support(j,k,fitters[j]),dual=ok&&support(j,k,cf[j]);covered+=ok?c[0]+c[1]:0;coveredDual+=dual?c[0]+c[1]:0;restricted+=dual?best:c[2]}A(restricted<=oracle+1e-12&&oracle<=1+1e-12,"ceiling");return{name,ba:score(ta[j]),absoluteLower:boots.map(w=>ta[j].reduce((a,v,i)=>a+w[i]*+(v===y[i]),0)).sort((a,b)=>a-b)[50],vsLAST:cmp(ta[j],ta[0]),vsCOUNT:cmp(ta[j],ta[1]),vsSUMCERT:cmp(ta[j],ta[2]),vsRUNCERT:cmp(ta[j],ta[3]),vsABS:cmp(ta[j],ta[4]),vsROT:cmp(ta[j],ta[9]),vsLAG:cmp(ta[j],ta[10]),vsREV:cmp(ta[j],ta[11]),covered,coveredDual,cells:cells.size,oracle,restricted,unseen:te.filter(z=>fitters[j].c[0][z.v[j]]+fitters[j].c[1][z.v[j]]===0).length,fluxDiff:te.filter(z=>z.v[4]!==z.v[5]).length,fluxNonzero:te.filter(z=>z.v[4]%5!==2).length,fluxBins:[0,1,2,3,4].map(k=>te.filter(z=>z.v[4]%5===k).length),distinctAbs:te.filter(z=>z.v[j]!==z.v[4]).length,vsEnd:cmp(ta[j],ta[12]),vsAmpRot:cmp(ta[j],ta[17]),vsAmpLag:cmp(ta[j],ta[18]),vsAmpRev:cmp(ta[j],ta[19]),ampRankDiff:te.filter(z=>z.v[12]!==z.v[4]).length,ampMidDiff:te.filter(z=>z.v[12]!==z.v[13]).length,ampBins:[0,1,2,3,4].map(k=>te.filter(z=>z.v[12]%5===k).length)}});
let diagnostics=[];
for(let j of [12,13,15,16]){
 let cells=te.map(z=>z.v[j]),lp=ta[0],sp=cells.map(k=>support(j,k,fitters[j])&&support(j,k,cf[j]));
 let groups=[0,1].flatMap(a=>[false,true].map(b=>ix.filter(i=>lp[i]===a&&sp[i]===b)));
 function cap(yy){let c=Array.from({length:2},()=>Array(sizes[j]).fill(0)),miss=0,last=0;
 for(let i=0;i<n;i++){let b=yy[i];last+=+(lp[i]===b)/(2*cls[b]);if(sp[i])c[b][cells[i]]++;else miss+=+(lp[i]===b)/(2*cls[b])}
 A(Math.abs(last-results[0].ba)<1e-12,"LAST unchanged");
 return miss+sum(c[0].map((x,k)=>Math.max(x/(2*cls[0]),c[1][k]/(2*cls[1]))))}
 let trueCap=cap(y);A(Math.abs(trueCap-results[j].restricted)<1e-12,"cap parent");
 let rg=rng(20261230+100*lo+j),nulls=[];
 for(let z=0;z<199;z++){let yy=y.slice();for(let ids of groups){let shift=ids.length>1?1+Math.floor(rg()*(ids.length-1)):0;
  ids.forEach((v,i)=>{yy[v]=y[ids[(i+shift)%ids.length]]});
  A(sum(ids.map(i=>yy[i]))===sum(ids.map(i=>y[i])),"margin");
 }nulls.push(cap(yy))}
 nulls.sort((a,b)=>a-b);diagnostics.push({name:names[j],support:sum(sp.map(Number)),groups:groups.map(a=>a.length),actual:trueCap,median:nulls[99],q95:nulls[189],max:nulls[198],geActual:nulls.filter(v=>v>=trueCap-1e-12).length,ge60:nulls.filter(v=>v>=.6).length,n:199});
}
windows.push({lo,hi,n,train:tr.length,cal:cal.length,cls,results,diagnostics})}return{fixtures,disagree,changed,expired,incoming,both,prefix,windows}}
if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(run(require("fs").readFileSync(process.argv[2],"utf8")),null,2));