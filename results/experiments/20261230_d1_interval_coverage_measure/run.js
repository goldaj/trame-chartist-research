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
 const oracle=yt.map((y,t)=>+(pt[t].includes(y))), count=yt.map((y,t)=>pt[t].filter(v=>v===y).length);
 const amb=pt.map(p=>+(p.includes(0)&&p.includes(1)));
 const diagRows=[0,1].map(k=>{
  const ix=yt.map((v,i)=>v===k?i:-1).filter(i=>i>=0),miss=ix.filter(t=>ta[0][t]!==yt[t]),ok=ix.filter(t=>ta[0][t]===yt[t]),repair=miss.filter(t=>oracle[t]),possibleDamage=ok.filter(t=>amb[t]);
  const expected=a=>a.reduce((s,t)=>s+count[t]/ids.length,0);
  return{class:k,n:ix.length,lastErrors:miss.length,reparable:repair.length,lastCorrect:ok.length,possibleDamage:possibleDamage.length,unanimousWrong:ix.length-ix.filter(t=>oracle[t]).length,ambiguous:ix.filter(t=>amb[t]).length,randomExpectedCorrect:expected(ix),randomExpectedRepairs:expected(miss),randomExpectedHarms:ok.length-expected(ok),minorityRepair:repair.filter(t=>count[t]*2<ids.length).length,majorityRepair:repair.filter(t=>count[t]*2>ids.length).length,tieRepair:repair.filter(t=>count[t]*2===ids.length).length,selectors:variants.map(([name,p])=>({name,R:miss.filter(t=>p[t]===yt[t]).length,D:ok.filter(t=>p[t]!==yt[t]).length,unresolvedReparable:repair.filter(t=>p[t]!==yt[t]).length,minorityRepair:repair.filter(t=>p[t]===yt[t]&&count[t]*2<ids.length).length}))}
 });
 A(diagRows.every(r=>r.reparable+r.unanimousWrong===r.lastErrors),"oracle partition");

 // The eligibility mask uses only existing fitted predictions and TRAIN state frequencies.
 const support=ids.map(j=>{let tab=Array.from({length:sizes[j]},()=>[0,0]);for(const z of tr)tab[z.v[j]][z.y]++;A(sum(tab.map(sum))===tr.length,"support mass");return tab});
 const thresholds=[["total",[0,5,20,50,100]],["both",[0,5,10,20,50]]];
 let eligibility=[];
 for(const [kind,levels] of thresholds){
  let prev=null;
  for(const k of levels){
   const active=te.map((z,t)=>ids.some((j,i)=>{const a=support[i][z.v[j]];return ta[j][t]!==ta[0][t]&&(kind==="total"?sum(a):Math.min(...a))>=k}));
   if(prev)A(active.every((v,t)=>!v||prev[t]),"nested threshold");else A(active.every((v,t)=>+v===amb[t]),"zero support mask");
   prev=active;
   const classes=[0,1].map(y=>{let ix=yt.map((v,i)=>v===y?i:-1).filter(i=>i>=0),miss=ix.filter(t=>ta[0][t]!==y),ok=ix.filter(t=>ta[0][t]===y);
   return{class:y,n:ix.length,errors:miss.length,correct:ok.length,repair:miss.filter(t=>active[t]).length,minority:miss.filter(t=>active[t]&&count[t]*2<ids.length).length,damage:ok.filter(t=>active[t]).length}});
   if(k===0)A(classes.every((c,i)=>c.repair===diagRows[i].reparable&&c.minority===diagRows[i].minorityRepair&&c.damage===diagRows[i].possibleDamage),"capacity identity");
   const baseline=classes.reduce((v,c)=>v+c.correct/(2*c.n),0),oracle=classes.reduce((v,c)=>v+(c.correct+c.repair)/(2*c.n),0);
   A(oracle>=baseline&&oracle<=1+1e-12,"ceiling");
   eligibility.push({kind,k,classes,baseline,oracle,active:active.filter(Boolean).length});
  }
 }
 result.push(...variants.map(([name,a])=>({name,ba:bt.score(a),absoluteLower:bt.absolute(a),vsLAST:bt.cmp(a,ta[0]),vsCOUNT:bt.cmp(a,ta[1]),vsBODY:bt.cmp(a,ta[18]),vsEQUAL:bt.cmp(a,variants[0][1]),vsCALBEST:bt.cmp(a,variants[1][1])})));


 // Compare continuous confidence of opposite and baseline-agreeing fitted heads.
 const probs=names.map((name,j)=>{
  let n=[0,0],c=Array.from({length:sizes[j]},()=>[0,0]);for(const z of tr){n[z.y]++;c[z.v[j]][z.y]++}
  return c.map((q,k)=>{let a=(j===8||j===15)?(legal.has(k%27)?4/(2*legal.size):0):4/sizes[j];let p=(q[0]+a)/(n[0]+4),r=(q[1]+a)/(n[1]+4);let d=p+r===0?0:(r-p)/(r+p);A(Number.isFinite(d)&&Math.abs(d)<=1,"likelihood margin");A(+(d>0)===fitters[j][k],"binary equivalence");return d;})
 });
 const softIDs=[],softSig=new Set();
 for(let j=0;j<names.length;j++){let sig=tr.concat(cal).map(z=>probs[j][z.v[j]].toPrecision(17)).join(",");if(!softSig.has(sig)){softSig.add(sig);softIDs.push(j)}}
 function marginSummary(values,ref){let a=[],b=[];for(let v of values){(+(v>0)===ref?a:b).push(Math.abs(v))}
  if(!a.length||!b.length)return [3,3,3];
  return [cmp3(Math.max(...b),Math.max(...a)),cmp3(sum(b)/b.length,sum(a)/a.length),cmp3(b.length,a.length)]
 }
 let mf=0;
 for(let a of [-1,-.5,0,.5,1])for(let b of [-1,-.5,0,.5,1])for(let c of [-1,-.5,0,.5,1])for(let ref of [0,1]){
  const v=marginSummary([a,b,c],ref);A(v.every(x=>Number.isInteger(x)&&x>=0&&x<=3),"range");A(JSON.stringify(v)===JSON.stringify(marginSummary([c,b,a],ref)),"permutation invariant");A(JSON.stringify(v)===JSON.stringify(marginSummary([a/2,b/2,c/2],ref)),"scaling");mf++
 }
 const all=tr.concat(cal,te),calstart=tr.length,teststart=tr.length+cal.length;
 let stats=all.map(z=>marginSummary(softIDs.map(j=>probs[j][z.v[j]]),fitters[0][z.v[0]]));
 const cfg=[["MARG-MAX",0,0,0],["MARG-MEAN",1,0,0],["MARG-COUNT",2,0,0],["MARG-MAX-LAG7",0,7,0],["MARG-MEAN-LAG7",1,7,0],["MARG-MAX-SHIFT",0,0,7],["MARG-MEAN-SHIFT",1,0,7]];
 function route(which,lag,sh,limit){let tab=Array.from({length:8},()=>[0,0]),n=[0,0];for(let i=0;i<cal.length;i++){
    let t=calstart+i, y=yc[(i+sh)%cal.length],ref=fitters[0][all[t].v[0]],code=4*ref+stats[t-lag][which];tab[code][y]++;n[y]++
  }
  let pred=[],codes=[],active=0;
  for(let i=0;i<limit;i++){let t=teststart+i,z=all[t],ref=fitters[0][z.v[0]],m=stats[t-lag][which],k=4*ref+m,c=tab[k],p=c[1]*n[0]>c[0]*n[1]?1:c[1]*n[0]<c[0]*n[1]?0:ref;
    // Unanimous current fitted heads: never override. Minimum calibration support fixed to 20.
    let v=stats[t][2]===3||sum(c)<20||m===3?ref:p;pred.push(v);codes.push(k);active+=+(v!==ref)
  }return {pred,codes,active,support:tab.map(sum)}
 }
 const ms=cfg.map(([name,j,l,sh])=>({name,...route(j,l,sh,te.length)}));
 let mprefix=0;
 for(let v=0;v<cfg.length;v++)for(let t=0;t<te.length;t+=31){let [,j,l,sh]=cfg[v];A(JSON.stringify(ms[v].pred.slice(0,t+1))===JSON.stringify(route(j,l,sh,t+1).pred),"frozen router prefix");mprefix++}
 result.push(...ms.map((z,j)=>({name:z.name,ba:bt.score(z.pred),absoluteLower:bt.absolute(z.pred),vsLAST:bt.cmp(z.pred,ta[0]),vsCOUNT:bt.cmp(z.pred,ta[1]),vsMARGCOUNT:bt.cmp(z.pred,ms[2].pred),vsLag:bt.cmp(z.pred,ms[j===0||j===3||j===5?3:4].pred),vsShift:bt.cmp(z.pred,ms[j===0||j===3||j===5?5:6].pred),active:z.active,support:z.support,codeDiffLag: j<2?z.codes.filter((v,t)=>v!==ms[j+3].codes[t]).length:null})));


 // Farthest-first cover on unlabeled TRAIN vote signatures. Ties are
 // deterministic, with observed frequency and then lexicographic priority.
 const bitsAll=all.map(z=>ids.map(j=>fitters[j][z.v[j]]).join(""));
 function hd(a,b){A(a.length===b.length,"shape");let d=0;for(let i=0;i<a.length;i++)d+=+(a[i]!==b[i]);return d}
 function cover(xs,n){
  let freq=new Map();for(let x of xs)freq.set(x,(freq.get(x)||0)+1);
  let v=[...freq.keys()].sort((a,b)=>freq.get(b)-freq.get(a)||a.localeCompare(b)),p=[v[0]],d=v.map(x=>hd(x,p[0]));
  while(p.length<Math.min(n,v.length)){let j=d.indexOf(Math.max(...d));A(d[j]>0&&!p.includes(v[j]),"new prototype");p.push(v[j]);d=d.map((x,i)=>Math.min(x,hd(v[i],v[j])))}
  return p
 }
 function assign(s,p){let d=p.map(x=>hd(s,x)),m=Math.min(...d);return[d.indexOf(m),m]}
 let hf=0;const words=Array.from({length:8},(_,j)=>j.toString(2).padStart(3,"0"));
 for(let a of words)for(let b of words){A(hd(a,b)===hd(b,a)&&hd(a,b)===3-hd(a,b.replace(/[01]/g,x=>x==="0"?"1":"0")),"distance fixture");A(hd(a,b)>=0&&hd(a,b)<=3,"distance range");hf++}
 for(let k=1;k<=8;k++){let p=cover(words,k);A(p.length===k&&new Set(p).size===k,"prototype count");A(words.every(w=>{let [j,d]=assign(w,p);return hd(w,p[j])===d&&p.every(x=>hd(w,x)>=d)}),"nearest");if(k===8)A(words.every(w=>assign(w,p)[1]===0),"complete cover");hf++}
 const cp=cover(bitsAll.slice(0,tr.length),16);A(cp.every(x=>bitsAll.slice(0,tr.length).includes(x)),"TRAIN support");let hspec=[4,8,16].flatMap(k=>[[`HAM${k}`,k,0,0],[`HAM${k}-LAG7`,k,7,0],[`HAM${k}-SHIFT`,k,0,7]]);
 function coverRoute(k,lag,sh,limit){let p=cp.slice(0,k),n=p.length,tab=Array.from({length:2*n},()=>[0,0]),cls=[0,0];
  for(let i=0;i<cal.length;i++){let t=calstart+i,y=yc[(i+sh)%cal.length],ref=fitters[0][all[t].v[0]],j=assign(bitsAll[t-lag],p)[0];tab[ref*n+j][y]++;cls[y]++}
  let pred=[],codes=[],supported=0,dist=0;
  for(let i=0;i<limit;i++){let t=teststart+i,ref=fitters[0][all[t].v[0]],[j,d]=assign(bitsAll[t-lag],p),s=ref*n+j,c=tab[s];let vote=c[1]*cls[0]>c[0]*cls[1]?1:c[1]*cls[0]<c[0]*cls[1]?0:ref,ok=Math.min(...c)>=5;pred.push(ok?vote:ref);codes.push(s);supported+=+ok;dist+=d}
  return {pred,codes,supported,meanDistance:dist/limit,cal:tab,nPrototypes:n}
 }
 const hh=hspec.map(([name,k,l,s])=>({name,...coverRoute(k,l,s,te.length)}));let hp=0;
 for(let j=0;j<hh.length;j++)for(let t=0;t<te.length;t+=31){let [,k,l,s]=hspec[j],z=coverRoute(k,l,s,t+1);A(JSON.stringify(z.pred)===JSON.stringify(hh[j].pred.slice(0,t+1))&&JSON.stringify(z.codes)===JSON.stringify(hh[j].codes.slice(0,t+1)),"cover prefix");hp++}
 result.push(...hh.map((z,j)=>{
  let seen=Array.from({length:2*z.nPrototypes},()=>[0,0]);for(let i=0;i<yt.length;i++)seen[z.codes[i]][yt[i]]++;
  let opt=0,restricted=0,mixed=0,mixedOrigins=0,unseen=0;
  for(let i=0;i<seen.length;i++){let c=seen[i],a=c[0]/(2*bt.cls[0]),b=c[1]/(2*bt.cls[1]),m=Math.max(a,b);opt+=m;restricted+=Math.min(...z.cal[i])>=5?m:(i<z.nPrototypes?a:b);if(c.every(x=>x>0)){mixed++;mixedOrigins+=sum(c)}if(sum(z.cal[i])===0)unseen+=sum(c)}
  A(restricted<=opt+1e-12&&opt<=1+1e-12,"ceiling");
  return {name:z.name,ba:bt.score(z.pred),absoluteLower:bt.absolute(z.pred),vsLAST:bt.cmp(z.pred,ta[0]),vsCOUNT:bt.cmp(z.pred,ta[1]),vsLag:bt.cmp(z.pred,hh[Math.floor(j/3)*3+1].pred),vsShift:bt.cmp(z.pred,hh[Math.floor(j/3)*3+2].pred),supported:z.supported,nPrototypes:z.nPrototypes,meanDistance:z.meanDistance,cal:z.cal,mixed,mixedOrigins,unseen,oracle:opt,restricted,codeDiffLag:z.codes.filter((v,t)=>v!==hh[Math.floor(j/3)*3+1].codes[t]).length}
 }));


 // Fixed LZ78 parsing of the most recent sixteen closed signs, not
 // a novel-word flag or a search over suffix lengths.
 function lz(w){let dict=new Set(),p="",n=0;for(let b of w){p+=b;if(!dict.has(p)){dict.add(p);n++;p=""}}return n+ +(p.length>0)}
 function tok(w){return [lz(w),sum([...w].map(Number))]}
 let lzf=0;
 for(let k=0;k<256;k++){let w=k.toString(2).padStart(8,"0"),[n,c]=tok(w),v=w.replace(/[01]/g,x=>x==="0"?"1":"0");A(n>=1&&n<=8&&n===lz(v)&&tok(v)[1]===8-c,"lz complement");A(tok([...w].reverse().join(""))[1]===c,"order count");lzf++}
 A(lz("00000000")===4&&lz("01010101")===5,"known parse");
 const ws=all.map(z=>{let i=(z.d-rows[0].d)/86400000-1;A(Number.isInteger(i)&&i>=16&&rows[i+1].d===z.d,"word origin");return Array.from({length:16},(_,j)=>+(rows[i-15+j].c>rows[i-16+j].c)).join("")});
 const lzs=ws.map(w=>tok(w)),rev=ws.map(w=>tok([...w].reverse().join("")));
 const lspec=[["LZ16",0,0,0],["LZ-COUNT16",1,0,0],["LZ-JOINT",2,0,0],["LZ-REV",0,1,0],["LZ-LAG7",0,2,0],["LZ-SHIFT",0,0,7],["LZ-JOINT-REV",2,1,0],["LZ-JOINT-LAG7",2,2,0],["LZ-JOINT-SHIFT",2,0,7]];
 function lroute(type,mode,shift,limit){
   const key=t=>{let ref=fitters[0][all[t].v[0]],v=mode===1?rev[t]:lzs[t-(mode===2?7:0)];A(v,"word history");return ref+":"+(type===2?v.join(","):v[type])};
   let counts=new Map(),cls=[0,0];for(let i=0;i<cal.length;i++){let k=key(calstart+i),y=yc[(i+shift)%cal.length],c=counts.get(k)||[0,0];c[y]++;cls[y]++;counts.set(k,c)}
   let pred=[],keys=[],supported=0;for(let i=0;i<limit;i++){let t=teststart+i,k=key(t),b=fitters[0][all[t].v[0]],c=counts.get(k)||[0,0],support=Math.min(...c)>=5;let vote=c[1]*cls[0]>c[0]*cls[1]?1:c[1]*cls[0]<c[0]*cls[1]?0:b;pred.push(support?vote:b);keys.push(k);supported+=+support}
   return{pred,keys,supported,calCells:counts.size};
 }
 let lzrs=lspec.map(([name,j,m,s])=>({name,...lroute(j,m,s,te.length)})),lp=0;
 for(let j=0;j<lzrs.length;j++)for(let t=0;t<te.length;t+=31){let [,a,b,c]=lspec[j];A(JSON.stringify(lroute(a,b,c,t+1).pred)===JSON.stringify(lzrs[j].pred.slice(0,t+1)),"LZ prefix");lp++}
 result.push(...lzrs.map((z,j)=>({name:z.name,ba:bt.score(z.pred),absoluteLower:bt.absolute(z.pred),vsLAST:bt.cmp(z.pred,ta[0]),vsCOUNT:bt.cmp(z.pred,ta[1]),vsCOUNT16:bt.cmp(z.pred,lzrs[1].pred),vsREV:bt.cmp(z.pred,lzrs[j===2||j>=6?6:3].pred),vsLAG:bt.cmp(z.pred,lzrs[j===2||j>=6?7:4].pred),vsSHIFT:bt.cmp(z.pred,lzrs[j===2||j>=6?8:5].pred),supported:z.supported,calCells:z.calCells,codeDiffRev:z.keys.filter((k,t)=>k!==lzrs[j===2||j>=6?6:3].keys[t]).length})));


 // Components of eight closed intervals, independently checked by graph connectivity.
 function component(v){let ordered=v.map(([l,h],i)=>({l,h,i})).sort((a,b)=>a.l-b.l||a.h-b.h||a.i-b.i),ranks=Array(v.length),end=-Infinity,n=0;for(let a of ordered){if(a.l>end){n++;end=a.h}else end=Math.max(end,a.h);ranks[a.i]=n-1}return {n,ranks}}
 function ct(v){let {n,ranks}=component(v),rank=k=>n===1?1:k===0?0:k===n-1?2:1;return [Math.min(n,3)-1,rank(ranks.at(-1)),rank(ranks[0])]}
 let cf=0;
 const ints=[[0,0],[0,1],[1,1],[1,2],[3,4],[2,3]];
 for(let a of ints)for(let b of ints)for(let c of ints)for(let d of ints){let v=[a,b,c,d],p=component(v),q=ct(v);let g=v.map((_,i)=>new Set([i]));for(let i=0;i<4;i++)for(let j=0;j<4;j++)if(v[i][0]<=v[j][1]&&v[j][0]<=v[i][1])g[i].add(j);for(let k=0;k<4;k++)for(let i=0;i<4;i++)if(g[i].has(k))for(let j of g[k])g[i].add(j);
 A(g.every((s,i)=>v.every((_,j)=>s.has(j)===(p.ranks[i]===p.ranks[j]))),"graph component");A(p.n===new Set(p.ranks).size,"rank count");let rev=ct(v.slice().reverse());A(rev[0]===q[0]&&rev[1]===q[2]&&rev[2]===q[1],"reversal");A(JSON.stringify(q)===JSON.stringify(ct(v.map(x=>x.map(y=>3*y+11)))),"affine invariant");cf++}
 const cc=all.map(z=>{let i=(z.d-rows[0].d)/86400000-1;A(Number.isInteger(i)&&i>=7,"origin");let v=rows.slice(i-7,i+1);return [ct(v.map(body)),ct(v.map(z=>[z.l,z.h]))]});
 const specs2=[["COMP-N",0,0,0,0],["COMP-RANK",0,1,0,0],["COMP-JOINT",0,3,0,0],["RANGE-N",1,0,0,0],["RANGE-RANK",1,1,0,0],["RANGE-JOINT",1,3,0,0],["COMP-REV",0,2,0,0],["COMP-JOINT-REV",0,4,0,0],["COMP-JOINT-LAG7",0,3,7,0],["COMP-JOINT-SHIFT",0,3,0,7],["COMP-RANK-LAG7",0,1,7,0]];
 function cr(src,type,lag,sh,limit){let key=t=>{let ref=fitters[0][all[t].v[0]],v=cc[t-lag][src];return ref+":"+(type===3?v[0]*3+v[1]:type===4?v[0]*3+v[2]:v[type])};let counts=new Map(),cls=[0,0];for(let i=0;i<cal.length;i++){let k=key(calstart+i),y=yc[(i+sh)%cal.length],c=counts.get(k)||[0,0];c[y]++;cls[y]++;counts.set(k,c)}
 let pred=[],keys=[],supported=0;for(let i=0;i<limit;i++){let t=teststart+i,k=key(t),b=fitters[0][all[t].v[0]],c=counts.get(k)||[0,0],ok=Math.min(...c)>=5;let vote=c[1]*cls[0]>c[0]*cls[1]?1:c[1]*cls[0]<c[0]*cls[1]?0:b;pred.push(ok?vote:b);keys.push(k);supported+=+ok}return{pred,keys,supported,counts}}
 let cv=specs2.map(([name,a,b,c,d])=>({name,...cr(a,b,c,d,te.length)})),cprefix=0;
 for(let j=0;j<cv.length;j++)for(let t=0;t<te.length;t+=31){let [,a,b,c,d]=specs2[j],z=cr(a,b,c,d,t+1);A(JSON.stringify(z.pred)===JSON.stringify(cv[j].pred.slice(0,t+1))&&JSON.stringify(z.keys)===JSON.stringify(cv[j].keys.slice(0,t+1)),"component prefix");cprefix++}
 result.push(...cv.map((z,j)=>{let cells=new Map();for(let i=0;i<yt.length;i++){let k=z.keys[i],c=cells.get(k)||[0,0];c[yt[i]]++;cells.set(k,c)}let oracle=0,restricted=0,unseen=0,mixed=0;for(let [k,c] of cells){let a=c[0]/(2*bt.cls[0]),b=c[1]/(2*bt.cls[1]),m=Math.max(a,b);oracle+=m;let s=z.counts.get(k)||[0,0];restricted+=Math.min(...s)>=5?m:(k.startsWith("0:")?a:b);if(sum(s)===0)unseen+=sum(c);if(c.every(x=>x>0))mixed+=sum(c)}A(restricted<=oracle+1e-12&&oracle<=1+1e-12,"ceiling");return{name:z.name,ba:bt.score(z.pred),absoluteLower:bt.absolute(z.pred),vsLAST:bt.cmp(z.pred,ta[0]),vsCOUNT:bt.cmp(z.pred,ta[1]),vsRANGE:bt.cmp(z.pred,cv[j===0?3:j===1||j===6||j===10?4:5].pred),vsREV:bt.cmp(z.pred,cv[j===1||j===6||j===10?6:7].pred),vsLAG:bt.cmp(z.pred,cv[j===1||j===6||j===10?10:8].pred),vsSHIFT:bt.cmp(z.pred,cv[9].pred),supported:z.supported,cells:cells.size,oracle,restricted,unseen,mixed,codeDiffRange:z.keys.filter((k,t)=>k!==cv[j===0?3:j===1||j===6||j===10?4:5].keys[t]).length}}));

 // Temporal seam: cross-cut intersection density on eight closed intervals.
 function seam(v){const n=v.length;A(n>=2,"seam length");let e=v.map(a=>v.map(b=>+(a[0]<=b[1]&&b[0]<=a[1]))),d=[];
  for(let k=1;k<n;k++){let a=0,brute=0;for(let i=0;i<k;i++)for(let j=k;j<n;j++){a+=e[i][j];brute+=+(Math.max(v[i][0],v[j][0])<=Math.min(v[i][1],v[j][1]))}A(a===brute,"seam crossing");d.push([a,k*(n-k)])}
  let min=d[0],places=[];const compare=(a,b)=>a[0]*b[1]-b[0]*a[1];for(let q of d)if(compare(q,min)<0)min=q;
  for(let k=1;k<n;k++)if(compare(d[k-1],min)===0)places.push(cmp3(2*k,n));let z=new Set(places);
  return [min[0]===0?0:4*min[0]<=min[1]?1:2,z.size===1?[...z][0]:3,cmp3(compare(d.at(-1),d[0]))]
 }
 let sf=0;for(let a of ints)for(let b of ints)for(let c of ints)for(let d of ints){let v=[a,b,c,d],x=seam(v),q=seam(v.slice().reverse());A(x[0]===q[0]&&(x[1]===3?q[1]===3:q[1]===2-x[1])&&q[2]===2-x[2],"seam reversal");A(JSON.stringify(x)===JSON.stringify(seam(v.map(a=>a.map(y=>3*y+11)))),"seam affine");sf++}
 A(JSON.stringify(seam(Array(8).fill([0,1])))===JSON.stringify([2,3,1]),"complete graph");
 A(seam(Array.from({length:8},(_,j)=>[j*2,j*2+1]))[0]===0,"empty graph");
 const seams=all.map(z=>{let i=(z.d-rows[0].d)/86400000-1;A(Number.isInteger(i)&&i>=7,"seam origin");let v=rows.slice(i-7,i+1);return [seam(v.map(body)),seam(v.map(z=>[z.l,z.h]))]});
 const sspec=[["SEAM-MIN",0,0,0,0],["SEAM-POS",0,1,0,0],["SEAM-EDGE",0,2,0,0],["SEAM-JOINT",0,3,0,0],["SEAM-RANGE-MIN",1,0,0,0],["SEAM-RANGE-POS",1,1,0,0],["SEAM-RANGE-EDGE",1,2,0,0],["SEAM-RANGE-JOINT",1,3,0,0],["SEAM-JOINT-REV",0,4,0,0],["SEAM-JOINT-LAG7",0,3,7,0],["SEAM-JOINT-SHIFT",0,3,0,7]];
 function sr(src,type,lag,sh,limit){let key=t=>{let ref=fitters[0][all[t].v[0]],v=seams[t-lag][src],p=v[1];return ref+":"+(type===3?v[0]*4+p:type===4?v[0]*4+(p===3?3:2-p):v[type])};let counts=new Map(),cls=[0,0];for(let i=0;i<cal.length;i++){let k=key(calstart+i),y=yc[(i+sh)%cal.length],c=counts.get(k)||[0,0];c[y]++;cls[y]++;counts.set(k,c)}
 let pred=[],keys=[],supported=0;for(let i=0;i<limit;i++){let t=teststart+i,k=key(t),b=fitters[0][all[t].v[0]],c=counts.get(k)||[0,0],ok=Math.min(...c)>=5;let vote=c[1]*cls[0]>c[0]*cls[1]?1:c[1]*cls[0]<c[0]*cls[1]?0:b;pred.push(ok?vote:b);keys.push(k);supported+=+ok}return{pred,keys,supported,counts}}
 let sv=sspec.map(([name,a,b,c,d])=>({name,...sr(a,b,c,d,te.length)})),sprefix=0;
 for(let j=0;j<sv.length;j++)for(let t=0;t<te.length;t+=31){let [,a,b,c,d]=sspec[j],z=sr(a,b,c,d,t+1);A(JSON.stringify(z.pred)===JSON.stringify(sv[j].pred.slice(0,t+1))&&JSON.stringify(z.keys)===JSON.stringify(sv[j].keys.slice(0,t+1)),"seam prefix");sprefix++}
 result.push(...sv.map((z,j)=>{let cells=new Map();for(let i=0;i<yt.length;i++){let k=z.keys[i],c=cells.get(k)||[0,0];c[yt[i]]++;cells.set(k,c)}let oracle=0,restricted=0,unseen=0,mixed=0;for(let [k,c] of cells){let a=c[0]/(2*bt.cls[0]),b=c[1]/(2*bt.cls[1]),m=Math.max(a,b);oracle+=m;let s=z.counts.get(k)||[0,0];restricted+=Math.min(...s)>=5?m:(k.startsWith("0:")?a:b);if(sum(s)===0)unseen+=sum(c);if(c.every(x=>x>0))mixed+=sum(c)}A(restricted<=oracle+1e-12&&oracle<=1+1e-12,"ceiling");return{name:z.name,ba:bt.score(z.pred),absoluteLower:bt.absolute(z.pred),vsLAST:bt.cmp(z.pred,ta[0]),vsCOUNT:bt.cmp(z.pred,ta[1]),vsRANGE:bt.cmp(z.pred,sv[j<4?j+4:j<8?j:7].pred),vsREV:bt.cmp(z.pred,sv[8].pred),vsLAG:bt.cmp(z.pred,sv[9].pred),vsSHIFT:bt.cmp(z.pred,sv[10].pred),supported:z.supported,cells:cells.size,oracle,restricted,unseen,mixed,codeDiffRange:z.keys.filter((k,t)=>k!==sv[j<4?j+4:j<8?j:7].keys[t]).length}}));

 // Minimum stabbing points. Strict separation because intervals are closed.
 function stab(v){let last=-Infinity,n=0;for(let [l,h] of v.slice().sort((a,b)=>a[1]-b[1]||a[0]-b[0]))if(l>last){last=h;n++}return n}
 function st(v){let n=stab(v),a=n-stab(v.slice(0,-1)),b=n-stab(v.slice(1));A(a>=0&&a<=1&&b>=0&&b<=1,"marginal");return [Math.min(n,4)-1,a,b,cmp3(a,b)]}
 let stabfix=0;
 for(let a of ints)for(let b of ints)for(let c of ints)for(let d of ints){let v=[a,b,c,d],n=stab(v),mx=0;for(let z=0;z<16;z++){let q=v.filter((_,i)=>z&(1<<i));if(q.every((a,i)=>q.slice(i+1).every(b=>a[1]<b[0]||b[1]<a[0])))mx=Math.max(mx,q.length)}A(n===mx,"min stab = max strict disjoint");let q=st(v),r=st(v.slice().reverse());A(q[0]===r[0]&&q[1]===r[2]&&q[2]===r[1]&&q[3]===2-r[3],"swap");A(JSON.stringify(q)===JSON.stringify(st(v.map(a=>a.map(x=>3*x+11)))),"affine");stabfix++}
 const stabLetters=all.map(z=>{let i=(z.d-rows[0].d)/86400000-1;A(Number.isInteger(i)&&i>=7,"origin");let v=rows.slice(i-7,i+1);return [st(v.map(body)),st(v.map(z=>[z.l,z.h]))]});
 const stSpecs=[["STAB-N",0,0,0,0],["STAB-MARG",0,1,0,0],["STAB-JOINT",0,4,0,0],["STAB-ASYM",0,3,0,0],["STAB-RANGE-N",1,0,0,0],["STAB-RANGE-MARG",1,1,0,0],["STAB-RANGE-JOINT",1,4,0,0],["STAB-RANGE-ASYM",1,3,0,0],["STAB-JOINT-OLD",0,5,0,0],["STAB-JOINT-LAG7",0,4,7,0],["STAB-JOINT-SHIFT",0,4,0,7]];
 function stroute(src,type,lag,sh,limit){let key=t=>{let ref=fitters[0][all[t].v[0]],v=stabLetters[t-lag][src];return ref+":"+(type===4?v[0]*2+v[1]:type===5?v[0]*2+v[2]:v[type])};let counts=new Map(),cls=[0,0];for(let i=0;i<cal.length;i++){let k=key(calstart+i),y=yc[(i+sh)%cal.length],c=counts.get(k)||[0,0];c[y]++;cls[y]++;counts.set(k,c)}
 let pred=[],keys=[],supported=0;for(let i=0;i<limit;i++){let t=teststart+i,k=key(t),b=fitters[0][all[t].v[0]],c=counts.get(k)||[0,0],ok=Math.min(...c)>=5;let vote=c[1]*cls[0]>c[0]*cls[1]?1:c[1]*cls[0]<c[0]*cls[1]?0:b;pred.push(ok?vote:b);keys.push(k);supported+=+ok}return{pred,keys,supported,counts}}
 let stv=stSpecs.map(([name,a,b,c,d])=>({name,...stroute(a,b,c,d,te.length)})),stprefix=0;
 for(let j=0;j<stv.length;j++)for(let t=0;t<te.length;t+=31){let [,a,b,c,d]=stSpecs[j],z=stroute(a,b,c,d,t+1);A(JSON.stringify(z.pred)===JSON.stringify(stv[j].pred.slice(0,t+1))&&JSON.stringify(z.keys)===JSON.stringify(stv[j].keys.slice(0,t+1)),"stab prefix");stprefix++}
 result.push(...stv.map((z,j)=>{let cells=new Map();for(let i=0;i<yt.length;i++){let k=z.keys[i],c=cells.get(k)||[0,0];c[yt[i]]++;cells.set(k,c)}let oracle=0,restricted=0,unseen=0,mixed=0;for(let [k,c] of cells){let a=c[0]/(2*bt.cls[0]),b=c[1]/(2*bt.cls[1]),m=Math.max(a,b);oracle+=m;let s=z.counts.get(k)||[0,0];restricted+=Math.min(...s)>=5?m:(k.startsWith("0:")?a:b);if(sum(s)===0)unseen+=sum(c);if(c.every(x=>x>0))mixed+=sum(c)}A(restricted<=oracle+1e-12&&oracle<=1+1e-12,"ceiling");return{name:z.name,ba:bt.score(z.pred),absoluteLower:bt.absolute(z.pred),vsLAST:bt.cmp(z.pred,ta[0]),vsCOUNT:bt.cmp(z.pred,ta[1]),vsRANGE:bt.cmp(z.pred,stv[j<4?j+4:j<8?j:6].pred),vsOLD:bt.cmp(z.pred,stv[8].pred),vsLAG:bt.cmp(z.pred,stv[9].pred),vsSHIFT:bt.cmp(z.pred,stv[10].pred),supported:z.supported,cells:cells.size,oracle,restricted,unseen,mixed,codeDiffRange:z.keys.filter((k,t)=>k!==stv[j<4?j+4:j<8?j:6].keys[t]).length}}));


 // Price-axis measure: unlike intersection graph, uses exact lengths.
 function coverage(v){
   let xs=[...new Set(v.flat())].sort((a,b)=>a-b),union=0,multiple=0,newLen=v.at(-1)[1]-v.at(-1)[0],oldLen=v[0][1]-v[0][0],newOnly=0,oldOnly=0,weighted=0;
   for(let j=1;j<xs.length;j++){let a=xs[j-1],b=xs[j],d=b-a,k=v.filter(z=>z[0]<=a&&z[1]>=b).length;if(k){union+=d;weighted+=k*d}if(k>=2)multiple+=d;if(k===1){if(v.at(-1)[0]<=a&&v.at(-1)[1]>=b)newOnly+=d;if(v[0][0]<=a&&v[0][1]>=b)oldOnly+=d}}
   A(weighted===sum(v.map(z=>z[1]-z[0]))&&multiple<=union&&newOnly<=newLen&&oldOnly<=oldLen,"mass");
   let bin=(a,b)=>b===0?3:3*a<=b?0:3*a<=2*b?1:2;
   return [bin(multiple,union),bin(newOnly,newLen),bin(oldOnly,oldLen),cmp3(newOnly*oldLen,oldOnly*newLen)];
 }
 let covfix=0;
 for(let a of ints)for(let b of ints)for(let c of ints)for(let d of ints){let v=[a,b,c,d],x=coverage(v),q=coverage(v.slice().reverse());A(x[0]===q[0]&&x[1]===q[2]&&x[2]===q[1]&&x[3]===2-q[3],"reverse");A(JSON.stringify(x)===JSON.stringify(coverage(v.map(z=>z.map(y=>3*y+11)))),"affine");let u=0,m=0,ne=0,ol=0;for(let i=0;i<4;i++){let k=v.filter(z=>z[0]<=i&&z[1]>=i+1).length;u+=+(k>0);m+=+(k>=2);ne+=+(k===1&&d[0]<=i&&d[1]>=i+1);ol+=+(k===1&&a[0]<=i&&a[1]>=i+1)}const bin=(a,b)=>b===0?3:3*a<=b?0:3*a<=2*b?1:2;A(JSON.stringify(x)===JSON.stringify([bin(m,u),bin(ne,d[1]-d[0]),bin(ol,a[1]-a[0]),cmp3(ne*(a[1]-a[0]),ol*(d[1]-d[0]))]),"unit grid");covfix++}
 const covLetters=all.map(z=>{let i=(z.d-rows[0].d)/86400000-1;A(Number.isInteger(i)&&i>=7,"origin");let v=rows.slice(i-7,i+1);return [coverage(v.map(body)),coverage(v.map(z=>[z.l,z.h]))]});
 const covSpecs=[["AREA-MULT",0,0,0,0],["AREA-NEW",0,1,0,0],["AREA-JOINT",0,4,0,0],["AREA-ASYM",0,3,0,0],["AREA-RANGE-MULT",1,0,0,0],["AREA-RANGE-NEW",1,1,0,0],["AREA-RANGE-JOINT",1,4,0,0],["AREA-RANGE-ASYM",1,3,0,0],["AREA-JOINT-OLD",0,5,0,0],["AREA-JOINT-LAG7",0,4,7,0],["AREA-JOINT-SHIFT",0,4,0,7]];
 function covroute(src,type,lag,sh,limit){let key=t=>{let ref=fitters[0][all[t].v[0]],v=covLetters[t-lag][src];return ref+":"+(type===4?v[0]*4+v[1]:type===5?v[0]*4+v[2]:v[type])};let counts=new Map(),cls=[0,0];for(let i=0;i<cal.length;i++){let k=key(calstart+i),y=yc[(i+sh)%cal.length],c=counts.get(k)||[0,0];c[y]++;cls[y]++;counts.set(k,c)}
 let pred=[],keys=[],supported=0;for(let i=0;i<limit;i++){let t=teststart+i,k=key(t),b=fitters[0][all[t].v[0]],c=counts.get(k)||[0,0],ok=Math.min(...c)>=5;let vote=c[1]*cls[0]>c[0]*cls[1]?1:c[1]*cls[0]<c[0]*cls[1]?0:b;pred.push(ok?vote:b);keys.push(k);supported+=+ok}return{pred,keys,supported,counts}}
 let covv=covSpecs.map(([name,a,b,c,d])=>({name,...covroute(a,b,c,d,te.length)})),covprefix=0;
 for(let j=0;j<covv.length;j++)for(let t=0;t<te.length;t+=31){let [,a,b,c,d]=covSpecs[j],z=covroute(a,b,c,d,t+1);A(JSON.stringify(z.pred)===JSON.stringify(covv[j].pred.slice(0,t+1))&&JSON.stringify(z.keys)===JSON.stringify(covv[j].keys.slice(0,t+1)),"cov prefix");covprefix++}
 result.push(...covv.map((z,j)=>{let cells=new Map();for(let i=0;i<yt.length;i++){let k=z.keys[i],c=cells.get(k)||[0,0];c[yt[i]]++;cells.set(k,c)}let oracle=0,restricted=0,unseen=0,mixed=0;for(let [k,c] of cells){let a=c[0]/(2*bt.cls[0]),b=c[1]/(2*bt.cls[1]),m=Math.max(a,b);oracle+=m;let s=z.counts.get(k)||[0,0];restricted+=Math.min(...s)>=5?m:(k.startsWith("0:")?a:b);if(sum(s)===0)unseen+=sum(c);if(c.every(x=>x>0))mixed+=sum(c)}A(restricted<=oracle+1e-12&&oracle<=1+1e-12,"ceiling");return{name:z.name,ba:bt.score(z.pred),absoluteLower:bt.absolute(z.pred),vsLAST:bt.cmp(z.pred,ta[0]),vsCOUNT:bt.cmp(z.pred,ta[1]),vsRANGE:bt.cmp(z.pred,covv[j<4?j+4:j<8?j:6].pred),vsOLD:bt.cmp(z.pred,covv[8].pred),vsLAG:bt.cmp(z.pred,covv[9].pred),vsSHIFT:bt.cmp(z.pred,covv[10].pred),supported:z.supported,cells:cells.size,oracle,restricted,unseen,mixed,codeDiffRange:z.keys.filter((k,t)=>k!==covv[j<4?j+4:j<8?j:6].keys[t]).length}}));

 windows.push({lo,hi,n:yt.length,train:tr.length,cal:cal.length,cls:bt.cls,results:result,diag:{out:te.filter(x=>x.v[28]%4>0).length,reentry:te.filter(x=>x.v[30]%4>0).length,both:te.filter(x=>x.v[28]%4===3).length,lag1Diff:te.filter(x=>x.v[34]!==x.v[35]).length,lag7Diff:te.filter(x=>x.v[34]!==x.v[36]).length,distinct:new Set(ta.map(a=>a.join(""))).size,uniqueTRAINCAL:ids.length,calBest:names[best],causalChecks,capacity:diagRows,eligibility,softIDs:softIDs.length,marginFixtures:mf,marginPrefixes:mprefix,hamFixtures:hf,hamPrefixes:hp,lzFixtures:lzf,lzPrefixes:lp,componentFixtures:cf,componentPrefixes:cprefix,seamFixtures:sf+2,seamPrefixes:sprefix,stabFixtures:stabfix,stabPrefixes:stprefix,covFixtures:covfix,covPrefixes:covprefix}})
}return{fixtures,prefix,legal:[...legal].sort((a,b)=>a-b),windows}}
if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(run(require("fs").readFileSync(process.argv[2],"utf8")),null,2));

