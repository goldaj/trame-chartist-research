function run(raw){
const A=(x,m)=>{if(!x)throw Error(m)},eq=(x,y)=>JSON.stringify(x)===JSON.stringify(y);
let hash=0xcbf29ce484222325n;for(let i=0;i<raw.length;i++)hash=((hash^BigInt(raw.charCodeAt(i)))*0x100000001b3n)&0xffffffffffffffffn;A(hash.toString(16)==="8bc16902c74ab2e0","hash");
const rows=raw.trimEnd().split("\n").slice(1).map(l=>{let a=l.split(",");return {d:Date.parse(a[0].replace(" ","T")),o:Math.round(Number(a[1])*100),h:Math.round(Number(a[2])*100),l:Math.round(Number(a[3])*100),c:Math.round(Number(a[4])*100),v:Number(a[5])}});
A(rows.length===3653&&rows[0].d===Date.UTC(2012,0,1)&&rows.at(-1).d===Date.UTC(2021,11,31),"dates");A(rows.every((r,i)=>Number.isSafeInteger(r.c)&&r.c>0&&Number.isFinite(r.v)&&r.v>=0&&(!i||r.d-rows[i-1].d===86400000)),"grid");
const sum=x=>x.reduce((a,b)=>a+b,0),ret=(rs,i)=>{let diff=rs[i].c-rs[i-1].c,q=Math.round(Math.abs(diff)*1e6/rs[i-1].c);return Math.sign(diff)*Math.max(diff===0?0:1,q)};
const names=["LAST","COUNT8","GAP-IMPULSE","GAP-PERSIST","GAP-SIDE","LONG-SIGN","LONG-TRANS","LONG-GAP-BALANCE","JOINT-ORIENT","JOINT-ORIENT-FIXED","JOINT-PERSIST","JOINT-PERSIST-FIXED","JOINT-SIDE","JOINT-SIDE-FIXED"],sizes=[2,18,...Array(6).fill(10),...Array(6).fill(50)];
function top(a,x){return +(2*a.filter(y=>y<x).length>=a.length)}
function cb(x){return x<=-3?0:x<0?1:x===0?2:x<3?3:4}
// Bracket only internal neutral intervals by consecutive nonzero symbols.
// No contribution from leading or trailing neutral symbols.
function gapGrammar(a,b){
 let q=a.map((x,j)=>x-b[j]),last=-1,imp=0,persist=0,side=0,total=0;
 for(let i=0;i<q.length;i++)if(q[i]!==0){
   if(last>=0){let gap=i-last-1;imp+=gap*(q[i]-q[last])/2;persist+=gap*q[i]*q[last];side+=gap*(q[i]+q[last])/2;total+=gap}
   last=i
 }
 A([imp,persist,side].every(x=>Number.isInteger(x)&&Math.abs(x)<=total)&&total<=6,"gap mass");
 return[imp,persist,side]
}
function longGrammar(a,b){
 let q=a.map((x,j)=>x-b[j]),last=-1,maxGap=0,sign=0,trans=0,pos=0,neg=0;
 for(let i=0;i<q.length;i++)if(q[i]!==0){
   if(last>=0){
     let gap=i-last-1;
     // Choose the most recent among maximum strictly positive internal gaps.
     if(gap>0&&gap>=maxGap){maxGap=gap;sign=q[i];trans=q[i]*q[last]}
     if(q[i]>0)pos=Math.max(pos,gap);else neg=Math.max(neg,gap)
   }
   last=i
 }
 A(maxGap>=0&&maxGap<=6&&Math.abs(sign)<=1&&Math.abs(trans)<=1&&Math.abs(pos-neg)<=6,"bound");
 A((maxGap===0)===(sign===0)&&(sign===0)===(trans===0),"open neutral");
 return[sign,trans,pos-neg]
}
function rb(j,x){return cb(x)}

const perm=v=>[v[0],v[2],v[3],v[1],v[4],v[5],v[6],v[7]];
function fixed(a,b){
 let ids=[0,1,2,3].filter(i=>a[i]!==b[i]),u=a.slice(),v=b.slice();for(let j=0;j<ids.length;j++){let i=ids[j],k=ids[(j+1)%ids.length];u[i]=a[k];v[i]=b[k]}return[u,v]
}
const joint=(p,l)=>p.map((x,j)=>5*cb(x)+cb(l[j]));
let fixtures=0,dist=[0,0,0],rawDist=[0,0,0],changed=0;
for(let mask=0;mask<6561;mask++){let t=mask,q=[];for(let i=0;i<8;i++){q.push(t%3-1);t=Math.floor(t/3)}let a=q.map(x=>+(x===1)),b=q.map(x=>+(x===-1)),[u,v]=fixed(a,b),p=gapGrammar(a,b),l=longGrammar(a,b),z=gapGrammar(u,v),m=longGrammar(u,v),j=joint(p,l),k=joint(z,m);
 A(sum(a)===sum(u)&&sum(b)===sum(v)&&eq(a.slice(4),u.slice(4))&&eq(b.slice(4),v.slice(4))&&a.every((x,i)=>(x===b[i])===(u[i]===v[i])),"matched support");
 for(let i=0;i<3;i++){A(Math.floor(j[i]/5)===cb(p[i])&&j[i]%5===cb(l[i]),"joint decomposition");dist[i]+=j[i]!==k[i];rawDist[i]+=cb(p[i])!==cb(z[i])}
 changed+=+(!eq(a,u));fixtures++}
function feat(rs,i){let v=Array.from({length:8},(_,j)=>ret(rs,i-7+j)),s=+(v[7]>0),n=sum(v.map(x=>+(x>0))),a=Array.from({length:8},(_,j)=>{let k=i-7+j;return top(Array.from({length:16},(_,t)=>ret(rs,k-16+t)),v[j])}),b=Array.from({length:8},(_,j)=>{let k=i-7+j;return top(rs.slice(k-16,k).map(z=>z.v),rs[k].v)}),p=gapGrammar(a,b),l=longGrammar(a,b),[u,w]=fixed(a,b),f=joint(gapGrammar(u,w),longGrammar(u,w)),r=joint(p,l);return [s,9*s+n,...p.map(x=>5*s+cb(x)),...l.map(x=>5*s+cb(x)),...r.flatMap((x,k)=>[25*s+x,25*s+f[k]])]}

let cases=[],prefix=0;for(let i=32;i<rows.length-1;i++){let v=feat(rows,i);A(v.every((x,j)=>Number.isInteger(x)&&x>=0&&x<sizes[j]),"code");if(i%31===0){A(eq(feat(rows.slice(0,i+1),i),v),"prefix");prefix++}cases.push({d:rows[i+1].d,y:+(rows[i+1].c>rows[i].c),v})}
function rng(seed){return()=>{seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return(seed>>>0)/4294967296}}
function fit(tr,j){let n=[0,0],c=Array.from({length:2},()=>Array(sizes[j]).fill(0));for(let z of tr){n[z.y]++;c[z.y][z.v[j]]++}A(c.every((a,y)=>sum(a)===n[y]),"mass");return {c,v:c[0].map((x,k)=>+((c[1][k]+4/sizes[j])/(n[1]+4)>(x+4/sizes[j])/(n[0]+4)))}}
const supported=(f,k)=>Math.min(f.c[0][k],f.c[1][k])>=5;
let windows=[];for(let lo=2015;lo<=2020;lo++){const hi=lo===2020?2022:lo+1,bound=Date.UTC(lo-1,0,1),start=Date.UTC(lo,0,1),end=Date.UTC(hi,0,1),tr=cases.filter(x=>x.d<bound),cal=cases.filter(x=>x.d>=bound&&x.d<start),te=cases.filter(x=>x.d>=start&&x.d<end);A(tr.at(-1).d<cal[0].d&&cal.at(-1).d<te[0].d,"split");let fitters=names.map((_,j)=>fit(tr,j)),cf=names.map((_,j)=>fit(cal,j)),y=te.map(z=>z.y),n=y.length,cls=[y.filter(x=>x===0).length,y.filter(x=>x===1).length],rd=rng(20261229+lo),ix=y.map((_,i)=>i),boots=Array.from({length:1000},()=>{let ii=[];while(ii.length<n){let k=Math.floor(rd()*n);for(let j=0;j<30&&ii.length<n;j++)ii.push((k+j)%n)}let ns=[0,0],a=new Float64Array(n);for(let i of ii){a[i]++;ns[y[i]]++}A(ns.every(x=>x>0),"nonexistent class");for(let i=0;i<n;i++)a[i]/=2*ns[y[i]];return a});
let ba=d=>d.reduce((a,x,i)=>a+x/(2*cls[y[i]]),0),score=d=>ba(d.map((v,i)=>+(v===y[i])));
function lower(dd){return boots.map(w=>dd.reduce((s,v,i)=>s+w[i]*v,0)).sort((a,b)=>a-b)[50]}
function cmp(a,b){let dd=a.map((v,i)=>+(v===y[i])- +(b[i]===y[i])),pos=ix.filter(i=>dd[i]===1),neg=ix.filter(i=>dd[i]===-1);return{delta:ba(dd),lower:lower(dd),repairs:pos.length,harms:neg.length,flips:pos.length+neg.length,byClass:[0,1].map(k=>({R:pos.filter(i=>y[i]===k).length,D:neg.filter(i=>y[i]===k).length}))}}
let pred=names.map((_,j)=>te.map(z=>j<2||supported(fitters[j],z.v[j])?fitters[j].v[z.v[j]]:fitters[0].v[z.v[0]]));
let result=names.map((name,j)=>{if(j<2)return{name,ba:score(pred[j])};let cells=new Map();for(let i=0;i<n;i++){let k=te[i].v[j],a=cells.get(k)||[0,0,0];a[y[i]]++;a[2]+=+(pred[0][i]===y[i])/(2*cls[y[i]]);cells.set(k,a)}let oracle=0,dual=0,cover=0,coverDual=0;for(let [k,c] of cells){let best=Math.max(c[0]/(2*cls[0]),c[1]/(2*cls[1]));oracle+=best;let ok=supported(fitters[j],k),d=ok&&supported(cf[j],k);cover+=ok?c[0]+c[1]:0;coverDual+=d?c[0]+c[1]:0;dual+=d?best:c[2]}A(dual<=oracle+1e-12,"ceiling");return{name,ba:score(pred[j]),absoluteLower:lower(pred[j].map((v,i)=>+(v===y[i]))),vsLAST:cmp(pred[j],pred[0]),vsCOUNT:cmp(pred[j],pred[1]),vsFixed:j>=8?cmp(pred[j],pred[j%2===0?j+1:j]):null,vsGap:j>=8?cmp(pred[j],pred[2+Math.floor((j-8)/2)]):null,vsLong:j>=8?cmp(pred[j],pred[5+Math.floor((j-8)/2)]):null,cover,coverDual,oracle,dual,differentCodeFromRotation:j>=8?te.filter(z=>z.v[j]!==z.v[j%2===0?j+1:j]).length:null,unseen:te.filter(z=>sum(fitters[j].c.map(a=>a[z.v[j]]))===0).length}});const pp=(z,j)=>{let f=fitters[j],c=z.v[j],n0=sum(f.c[0]),n1=sum(f.c[1]),a=(f.c[0][c]+4/sizes[j])/(n0+4),b=(f.c[1][c]+4/sizes[j])/(n1+4);return b/(a+b)};
const baseP=te.map(z=>pp(z,0));
const useP=(z,j,i)=>supported(fitters[j],z.v[j])?pp(z,j):baseP[i];
const losses=p=>({b:p.map((x,i)=>(x-y[i])**2),l:p.map((x,i)=>-Math.log(Math.max(1e-12,y[i]?x:1-x)))});
function compProb(p,b){let q=losses(p),r=losses(b),d=r.b.map((x,i)=>x-q.b[i]),e=r.l.map((x,i)=>x-q.l[i]);return{brier:ba(q.b),logloss:ba(q.l),brierGain:ba(d),brierLower:lower(d),logGain:ba(e),logLower:lower(e)}}
const countP=te.map(z=>pp(z,1));
let extra=[];
for(let k=0;k<3;k++){
 const j=8+2*k,g=2+k,l=5+k,jn=names[j],jp=te.map((z,i)=>useP(z,j,i)),gp=te.map((z,i)=>useP(z,g,i)),lp=te.map((z,i)=>useP(z,l,i)),m=gp.map((x,i)=>(x+lp[i])/2);
 A(eq(jp.map(q=>+(q>.5)),pred[j])&&eq(gp.map(q=>+(q>.5)),pred[g])&&eq(lp.map(q=>+(q>.5)),pred[l]),"parent posterior parity");
 for(let policy of ["MARGINAL","HALF","SHRINK"]){
   let weight=[],p=te.map((z,i)=>{let c=z.v[j],n=Math.min(fitters[j].c[0][c],fitters[j].c[1][c]);let w=policy==="MARGINAL"?0:policy==="HALF"?(n>=5?.5:0):n/(n+10);A(w>=0&&w<1,"weight");weight.push(w);let q=pp(z,j);return w*q+(1-w)*m[i]});
   let v=p.map(q=>+(q>.5));extra.push({name:jn+"-"+policy,ba:score(v),absoluteLower:lower(v.map((x,i)=>+(x===y[i]))),vsLAST:cmp(v,pred[0]),vsCOUNT:cmp(v,pred[1]),vsJoint:cmp(v,pred[j]),vsGap:cmp(v,pred[g]),vsLong:cmp(v,pred[l]),vsFixed:cmp(v,pred[j+1]),meanJointWeight:sum(weight)/n,nonzeroJoint:weight.filter(x=>x>0).length,lossLAST:compProb(p,baseP),lossCOUNT:compProb(p,countP),lossJoint:compProb(p,jp),lossGap:compProb(p,gp),lossLong:compProb(p,lp)});
 }
}
result.push(...extra);
windows.push({lo,hi,n,train:tr.length,cal:cal.length,cls,result})}
return{fixtures,dist,rawDist,changed,prefix,windows}}
if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(run(require("fs").readFileSync(process.argv[2],"utf8")),null,2));
