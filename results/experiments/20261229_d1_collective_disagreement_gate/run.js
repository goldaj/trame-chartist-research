function run(raw){
const A=(x,m)=>{if(!x)throw Error(m)};let h=0xcbf29ce484222325n;for(let i=0;i<raw.length;i++)h=((h^BigInt(raw.charCodeAt(i)))*0x100000001b3n)&0xffffffffffffffffn;A(h.toString(16)==="8bc16902c74ab2e0","hash");
const names=["LAST","COUNT8","PAIR","CHAIN","TRI","REL-CENTER","OLDER","SWAP","LEGAL","BPAIR","BCHAIN","BTRI","BCENTER","BOLDER","BSWAP","BLEGAL","DISJOINT-MASK","GAP3","BODY3","GAP-BODY","GAP-DOM","GAP-LAG","GAP-LAG7","GAP-COUNT8","GAP-ABS","OPEN-LOC","OPEN-CLOSE-LOC"],sizes=[2,18,6,18,54,54,54,54,54,6,18,54,54,54,54,54,16,6,6,18,18,18,18,18,4,6,18],sum=a=>a.reduce((x,y)=>x+y,0);function rng(seed){return()=>{seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return(seed>>>0)/4294967296}}
const rows=raw.trimEnd().split("\n").slice(1).map(l=>{let a=l.split(",");return {d:Date.parse(a[0].replace(" ","T")),o:Math.round(Number(a[1])*100),h:Math.round(Number(a[2])*100),l:Math.round(Number(a[3])*100),c:Math.round(Number(a[4])*100),v:Number(a[5])}});
A(rows.length===3653&&rows[0].d===Date.UTC(2012,0,1)&&rows.at(-1).d===Date.UTC(2021,11,31),"dates");A(rows.every((r,i)=>[r.o,r.h,r.l,r.c].every(x=>Number.isSafeInteger(x)&&x>0)&&Number.isFinite(r.v)&&r.v>=0&&r.h>=r.l&&r.h>=Math.max(r.o,r.c)&&r.l<=Math.min(r.o,r.c)&&(!i||r.d-rows[i-1].d===86400000)),"grid");
const med=a=>a.slice().sort((x,y)=>x-y)[3];
function rel(A,B){return A[1]<B[0]?0:A[0]>B[1]?2:1}
function tri(A,B,C){return 9*rel(A,B)+3*rel(B,C)+rel(A,C)}
function inv(k){return 9*(2-Math.floor(k/3)%3)+3*(2-Math.floor(k/9))+(2-k%3)}
const legal=new Set(),iv=[];for(let a=0;a<6;a++)for(let b=a;b<6;b++)iv.push([a,b]);
let fixtures=0;for(let a of iv)for(let b of iv)for(let c of iv){let k=tri(a,b,c);legal.add(k);A(inv(k)===tri(c,b,a)&&inv(inv(k))===k,"swap");A(k===tri(...[a,b,c].map(x=>x.map(y=>y+17))),"translation");if(rel(a,b)===0&&rel(b,c)===0)A(rel(a,c)===0,"transitive left");if(rel(a,b)===2&&rel(b,c)===2)A(rel(a,c)===2,"transitive right");fixtures++}
const contain=[];for(let a of iv)for(let b of iv)if(a[0]<=b[0]&&b[1]<=a[1])contain.push([a,b]);
for(let [a,b] of contain)for(let [c,d] of contain){let p=rel(a,c),q=rel(b,d);if(p!==1)A(p===q,"nested disjunction");A(p!==0||q!==2,"no inversion");A(q===rel(b.map(z=>3*z+17),d.map(z=>3*z+17)),"scale");fixtures++}
const body=z=>[Math.min(z.o,z.c),Math.max(z.o,z.c)];
function cmp3(a,b=0){return a>b?2:a<b?0:1}
function gb(rs,i){let g=rs[i].o-rs[i-1].c,b=rs[i].c-rs[i].o;A(g+b===rs[i].c-rs[i-1].c,"gap sum");return[g,b]}
function loc(v,p){return v<p.l?0:v>p.h?2:1}
for(let o=1;o<=8;o++)for(let c=1;c<=8;c++)for(let p=1;p<=8;p++){let g=o-p,b=c-o;A(g+b===c-p&&cmp3(g)===cmp3(3*g)&&cmp3(Math.abs(g),Math.abs(b))===cmp3(3*Math.abs(g),3*Math.abs(b)),"gap fixture");fixtures++}
function parentFeat(rs,i){let r=rs[i],p=rs[i-1],sign=+(r.c>p.c),bits=Array.from({length:8},(_,j)=>+(rs[i-7+j].c>rs[i-8+j].c)),v=rs.slice(i-2,i+1).map(z=>[z.l,z.h]),shape=rs.slice(i-2,i+1).map(z=>[z.l-z.c,z.h-z.c]),old=rs.slice(i-5,i-2).map(z=>[z.l,z.h]),k=tri(...v);A(legal.has(k),"legal observed");let b=rs.slice(i-2,i+1).map(body),bc=rs.slice(i-2,i+1).map(z=>body(z).map(y=>y-z.c)),bo=rs.slice(i-5,i-2).map(body),t=tri(...b),m=0;A(legal.has(t),"body legal");for(let [j,[x,y]] of [[0,[0,1]],[1,[1,2]],[2,[0,2]]]){let pr=rel(v[x],v[y]),qr=rel(b[x],b[y]);A(pr===1||pr===qr,"containment");m+= +(pr!==qr)*2**j}let [g,z]=gb(rs,i),gl=gb(rs,i-1)[0],gr=gb(rs,i-7)[0],cnt=sum(Array.from({length:8},(_,j)=>+(gb(rs,i-j)[0]!==0))),ol=loc(r.o,p),cl=loc(r.c,p);return[sign,9*sign+sum(bits),3*sign+rel(v[1],v[2]),9*sign+3*rel(v[0],v[1])+rel(v[1],v[2]),27*sign+k,27*sign+tri(...shape),27*sign+tri(...old),27*sign+inv(k),27*sign+k,3*sign+rel(b[1],b[2]),9*sign+3*rel(b[0],b[1])+rel(b[1],b[2]),27*sign+t,27*sign+tri(...bc),27*sign+tri(...bo),27*sign+inv(t),27*sign+t,8*sign+m,3*sign+cmp3(g),3*sign+cmp3(z),9*sign+3*cmp3(g)+cmp3(z),9*sign+3*cmp3(g)+cmp3(Math.abs(g),Math.abs(z)),9*sign+3*cmp3(gl)+cmp3(z),9*sign+3*cmp3(gr)+cmp3(z),9*sign+cnt,2*sign+ +(g!==0),3*sign+ol,9*sign+3*ol+cl]}

names.push("EXTREME-PAIR","OUT-MASK","OUT-CLOSE","REENTRY-MASK","EXTENT-DOM","WIDTH","OVERLAP","DOM-CLOSE","DOM-LAG1","DOM-LAG7");sizes.push(18,8,24,8,6,6,6,18,18,18);
function ext(r,p){let up=Math.max(0,r.h-p.h),dn=Math.max(0,p.l-r.l),m=+(up>0)+2*(dn>0),c=loc(r.c,p),k=3*cmp3(r.h,p.h)+cmp3(r.l,p.l),w=cmp3(r.h-r.l,p.h-p.l),z=Math.max(0,Math.min(r.h,p.h)-Math.max(r.l,p.l)),ov=z===0?0:z===p.h-p.l?2:1,dom=cmp3(up,dn),re=c===1?m:0;return[k,m,3*m+c,re,dom,w,ov,3*dom+c]}
for(let a of iv)for(let b of iv)for(let c=a[0];c<=a[1];c++){let r={l:a[0],h:a[1],c},p={l:b[0],h:b[1]},x=ext(r,p),f=z=>({l:3*z.l+17,h:3*z.h+17,c:3*z.c+17});A(JSON.stringify(ext(f(r),f(p)))===JSON.stringify(x),"excursion translation/scale");A(x[1]===+(r.h>p.h)+2*(r.l<p.l),"strict");A(x[3]===(loc(c,p)===1?x[1]:0),"reentry");fixtures++}
function feat(rs,i){let b=parentFeat(rs,i),r=rs[i],p=rs[i-1],sign=b[0],x=ext(r,p),u=[9,4,12,4,3,3,3,9];return b.concat(x.map((v,j)=>u[j]*sign+v),9*sign+3*ext(rs[i-1],rs[i-2])[4]+loc(r.c,p),9*sign+3*ext(rs[i-7],rs[i-8])[4]+loc(r.c,p))}
let cases=[],prefix=0;for(let i=32;i<rows.length-1;i++){let v=feat(rows,i);A(v.every((x,j)=>Number.isInteger(x)&&x>=0&&x<sizes[j]),"code");if(i%31===0){A(JSON.stringify(feat(rows.slice(0,i+1),i))===JSON.stringify(v),"prefix");prefix++}cases.push({d:rows[i+1].d,y:+(rows[i+1].c>rows[i].c),v})}
function fit(tr,j){let size=sizes[j],n=[0,0],c=Array.from({length:2},()=>Array(size).fill(0));for(let z of tr){n[z.y]++;c[z.y][z.v[j]]++}A(c.every((a,y)=>sum(a)===n[y]),"mass");return c[0].map((x,k)=>{let a=(j===8||j===15)?(legal.has(k%27)?4/(2*legal.size):0):4/size;return +((c[1][k]+a)/(n[1]+4)>(x+a)/(n[0]+4))})}
let windows=[];for(let lo=2015;lo<=2020;lo++){
 const hi=lo===2020?2022:lo+1,bound=Date.UTC(lo-1,0,1),start=Date.UTC(lo,0,1),end=Date.UTC(hi,0,1),
 tr=cases.filter(x=>x.d<bound),cal=cases.filter(x=>x.d>=bound&&x.d<start),te=cases.filter(x=>x.d>=start&&x.d<end);
 A(tr.at(-1).d<cal[0].d&&cal.at(-1).d<te[0].d,"split");
 let fitters=names.map((_,j)=>fit(tr,j)),tc=fitters.map((f,j)=>cal.map(z=>f[z.v[j]])),ta=fitters.map((f,j)=>te.map(z=>f[z.v[j]])),yc=cal.map(z=>z.y),yt=te.map(z=>z.y);
 function bootstrap(y,seed){let n=y.length,cls=[y.filter(x=>x===0).length,y.filter(x=>x===1).length],rd=rng(seed),ix=y.map((_,i)=>i),boots=Array.from({length:1000},()=>{let ii=[];while(ii.length<n){let k=Math.floor(rd()*n);for(let j=0;j<30&&ii.length<n;j++)ii.push((k+j)%n)}let ns=[0,0],a=new Float64Array(n);for(let i of ii){a[i]++;ns[y[i]]++}A(ns.every(x=>x>0),"nonexistent class");for(let i=0;i<n;i++)a[i]/=2*ns[y[i]];return a});
 let ba=d=>d.reduce((a,x,i)=>a+x/(2*cls[y[i]]),0);
 function cmp(a,b){let dd=a.map((v,i)=>+(v===y[i])- +(b[i]===y[i])),pos=ix.filter(i=>dd[i]===1),neg=ix.filter(i=>dd[i]===-1);let bt=boots.map(w=>{let s=0;for(let i of pos)s+=w[i];for(let i of neg)s-=w[i];return s}).sort((a,b)=>a-b);return{delta:ba(dd),lower:bt[50],repairs:pos.length,harms:neg.length,flips:pos.length+neg.length,byClass:[0,1].map(k=>({R:pos.filter(i=>y[i]===k).length,D:neg.filter(i=>y[i]===k).length}))}}
 return{cmp,score:d=>ba(d.map((v,i)=>+(v===y[i]))),absolute:d=>{let ok=d.map((v,i)=>+(v===y[i]));return boots.map(w=>ok.reduce((a,x,i)=>a+x*w[i],0)).sort((a,b)=>a-b)[50]},cls}}
 let bt=bootstrap(yt,20261229+lo);
 let result=ta.map((a,j)=>j<27?({name:names[j],ba:bt.score(a)}):({name:names[j],ba:bt.score(a),absoluteLower:bt.absolute(a),vsLAST:bt.cmp(a,ta[0]),vsCOUNT:bt.cmp(a,ta[1]),vsBODY:bt.cmp(a,ta[18]),vsGAPBODY:bt.cmp(a,ta[19]),vsOPENCLOSE:bt.cmp(a,ta[26]),unseen:te.filter(x=>!tr.some(z=>z.v[j]===x.v[j])).length}));
 
 // TRAIN/CAL exact prediction-signature deduplication, not evaluated on MONITOR.
 const signatures=new Set(),ids=[];
 for(let j=0;j<names.length;j++){let sig=tr.map(z=>fitters[j][z.v[j]]).join("")+"|"+tc[j].join("");if(!signatures.has(sig)){signatures.add(sig);ids.push(j)}}
 const nc=[tr.filter(z=>z.y===0).length,tr.filter(z=>z.y===1).length],cw=nc.map(x=>tr.length/(2*x));
 const pc=yc.map((_,t)=>ids.map(j=>tc[j][t])),pt=yt.map((_,t)=>ids.map(j=>ta[j][t]));
 function vote(p,w,last){const v=p.reduce((a,x,j)=>a+w[j]*(2*x-1),0);return Math.abs(v)<1e-12?last:+(v>0)}
 function evaluate(pc,yc,pt,yt,decay,lag,kind,cw){
  let all=pc.concat(pt),y=yc.concat(yt),loss=ids.map(()=>0),pred=[],last=0;
  for(let t=0;t<all.length;t++){
   const k=t-1-lag;
   if(k>=0){for(let j=0;j<loss.length;j++)loss[j]=decay*loss[j]+cw[y[k]]*+(all[k][j]!==y[k]);}
   if(t<pc.length)continue;
   if(kind==="winner"){let j=loss.indexOf(Math.min(...loss));pred.push(all[t][j]);}
   else{let m=Math.min(...loss),w=loss.map(l=>Math.exp(-0.2*(l-m)));pred.push(vote(all[t],w,all[t][last]));}
  }return pred
 }
 let calLoss=ids.map(j=>tc[j].reduce((a,v,t)=>a+cw[yc[t]]*+(v!==yc[t]),0)),best=ids[calLoss.indexOf(Math.min(...calLoss))];
 let variants=[["EQUAL",pt.map(p=>vote(p,p.map(()=>1),p[0]))],["CAL-BEST",ta[best]]];
 let specs=[["EWA-97",.97,0,"soft"],["EWA-995",.995,0,"soft"],["EWA-97-DELAY7",.97,7,"soft"],["EWA-995-DELAY7",.995,7,"soft"],["WIN-97",.97,0,"winner"],["WIN-97-DELAY7",.97,7,"winner"]];
 let causalChecks=0;
 for(const [name,decay,lag,kind] of specs){
   let a=evaluate(pc,yc,pt,yt,decay,lag,kind,cw);
   for(let t=0;t<pt.length;t+=31){let b=evaluate(pc,yc,pt.slice(0,t+1),yt.slice(0,t).concat(1-yt[t]),decay,lag,kind,cw);A(JSON.stringify(a.slice(0,t+1))===JSON.stringify(b),"router causality");causalChecks++}
   variants.push([name,a])
 }
 result.push(...variants.map(([name,a])=>({name,ba:bt.score(a),absoluteLower:bt.absolute(a),vsLAST:bt.cmp(a,ta[0]),vsCOUNT:bt.cmp(a,ta[1]),vsBODY:bt.cmp(a,ta[18]),vsEQUAL:bt.cmp(a,variants[0][1]),vsCALBEST:bt.cmp(a,variants[1][1])})));


 // Fixed collective disagreement gate, trained exclusively on CAL.
 function gateFeatures(p,kind){
  let s=2*p[0]-1,d=p.filter(x=>x!==p[0]).length/p.length;
  let a=[1,s,d,s*d];if(kind==="ID")a.push(...p.map(x=>s*+(x!==p[0])/Math.sqrt(p.length)));return a;
 }
 function gateFit(pc,y,kind){
  let K=pc[0].length,n=y.length,cls=[y.filter(x=>x===0).length,y.filter(x=>x===1).length];
  A(cls.every(x=>x>0),"cal class");
  if(kind==="TABLE"){
   let c=Array.from({length:2},()=>Array(2*K).fill(0));
   let key=p=>p[0]*K+p.filter(x=>x!==p[0]).length;
   pc.forEach((p,i)=>c[y[i]][key(p)]++);
   let alpha=4/(2*K);
   return p=>{let k=key(p);if(!c[0][k]&&!c[1][k])return p[0];let a=(c[0][k]+alpha)/(cls[0]+4),b=(c[1][k]+alpha)/(cls[1]+4);return a===b?p[0]:+(b>a)};
  }
  let x=pc.map(p=>gateFeatures(p,kind)),w=x[0].map(()=>0);
  for(let it=0;it<1000;it++){
   let g=w.map(()=>0);
   for(let i=0;i<n;i++){let z=sum(w.map((v,j)=>v*x[i][j])),pr=1/(1+Math.exp(-z)),e=(pr-y[i])/(2*cls[y[i]]);for(let j=0;j<w.length;j++)g[j]+=e*x[i][j]}
   w=w.map((v,j)=>v-0.2*(g[j]+(j?0.1*v:0)));
  }
  A(w.every(Number.isFinite),"gate finite");
  return p=>{let z=sum(gateFeatures(p,kind).map((v,j)=>v*w[j]));return Math.abs(z)<1e-12?p[0]:+(z>0)};
 }
 let gateRows=[],gatePred=[],calCells=new Set(pc.map(p=>p[0]+":"+p.filter(x=>x!==p[0]).length)),calPatterns=new Set(pc.map(p=>p.join("")));
 let shifted=yc.map((_,i)=>yc[(i+7)%yc.length]),gateChecks=0;
 for(let kind of ["COUNT","ID","TABLE"]){
   for(let placebo of [false,true]){
    let f=gateFit(pc,placebo?shifted:yc,kind),predict=p=>p.every(x=>x===p[0])?p[0]:f(p),a=pt.map(predict);
    for(let i=0;i<pt.length;i+=31){A(JSON.stringify(a.slice(0,i+1))===JSON.stringify(pt.slice(0,i+1).map(predict)),"gate prefix");gateChecks++}
    let name=kind+(kind==="TABLE"?"-COUNT":"-LOGIT")+(placebo?"-SHIFT7":""),cnt=bt.cmp(a,ta[0]);
    let possibleR=[0,0],possibleD=[0,0];for(let i=0;i<pt.length;i++)if(pt[i].some(x=>x!==pt[i][0])){if(pt[i][0]===yt[i])possibleD[yt[i]]++;else possibleR[yt[i]]++}
    let row={name,ba:bt.score(a),absoluteLower:bt.absolute(a),vsLAST:cnt,vsCOUNT:bt.cmp(a,ta[1]),vsBODY:bt.cmp(a,ta[18]),vsEQUAL:bt.cmp(a,variants[0][1]),vsCALBEST:bt.cmp(a,variants[1][1]),possibleR,possibleD,repairFraction:cnt.byClass.map((v,j)=>possibleR[j]?v.R/possibleR[j]:null),damageFraction:cnt.byClass.map((v,j)=>possibleD[j]?v.D/possibleD[j]:null)};
    gateRows.push(row);gatePred.push(a);
   }
   gateRows[gateRows.length-2].vsShift7=bt.cmp(gatePred.at(-2),gatePred.at(-1));
 }
 result.push(...gateRows);

 windows.push({lo,hi,n:yt.length,train:tr.length,cal:cal.length,cls:bt.cls,results:result,diag:{out:te.filter(x=>x.v[28]%4>0).length,reentry:te.filter(x=>x.v[30]%4>0).length,both:te.filter(x=>x.v[28]%4===3).length,lag1Diff:te.filter(x=>x.v[34]!==x.v[35]).length,lag7Diff:te.filter(x=>x.v[34]!==x.v[36]).length,distinct:new Set(ta.map(a=>a.join(""))).size,uniqueTRAINCAL:ids.length,calBest:names[best],causalChecks,gateChecks,calCells:calCells.size,calPatterns:calPatterns.size,unseenCells:pt.filter(p=>!calCells.has(p[0]+":"+p.filter(x=>x!==p[0]).length)).length,unseenPatterns:pt.filter(p=>!calPatterns.has(p.join(""))).length}})
}return{fixtures,prefix,legal:[...legal].sort((a,b)=>a-b),windows}}
if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(run(require("fs").readFileSync(process.argv[2],"utf8")),null,2));
