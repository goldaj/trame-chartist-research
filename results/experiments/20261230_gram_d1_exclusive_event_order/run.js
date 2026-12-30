function run(raw){
const A=(x,m)=>{if(!x)throw Error(m)},eq=(x,y)=>JSON.stringify(x)===JSON.stringify(y);
let hash=0xcbf29ce484222325n;for(let i=0;i<raw.length;i++)hash=((hash^BigInt(raw.charCodeAt(i)))*0x100000001b3n)&0xffffffffffffffffn;A(hash.toString(16)==="8bc16902c74ab2e0","hash");
const rows=raw.trimEnd().split("\n").slice(1).map(l=>{let a=l.split(",");return {d:Date.parse(a[0].replace(" ","T")),o:Math.round(Number(a[1])*100),h:Math.round(Number(a[2])*100),l:Math.round(Number(a[3])*100),c:Math.round(Number(a[4])*100),v:Number(a[5])}});
A(rows.length===3653&&rows[0].d===Date.UTC(2012,0,1)&&rows.at(-1).d===Date.UTC(2021,11,31),"dates");A(rows.every((r,i)=>Number.isSafeInteger(r.c)&&r.c>0&&Number.isFinite(r.v)&&r.v>=0&&(!i||r.d-rows[i-1].d===86400000)),"grid");
const sum=x=>x.reduce((a,b)=>a+b,0),ret=(rs,i)=>{let diff=rs[i].c-rs[i-1].c,q=Math.round(Math.abs(diff)*1e6/rs[i-1].c);return Math.sign(diff)*Math.max(diff===0?0:1,q)};
const names=["LAST","COUNT8","VOL-SIGNED","VOL-ABS","VOL-SIGN","VOL-TIME","VOL-ROT","VOL-LAG7","VOL-REV","RANGE-SIGNED","VOL-CHANGE","VOL-CHANGE-ABS","L1","L1-ROT","L2","L2-ROT","MOMENT","MOMENT-ROT","HIST-CROSS","HIST-CROSS-ROT","HIST-ENTER","HIST-ENTER-ROT","HIST-EXIT","HIST-EXIT-ROT","BLOCK-MAX","BLOCK-MAX-ROT","BLOCK-BAL","BLOCK-BAL-ROT","BLOCK-LATE","BLOCK-LATE-ROT","EXCL-PAIR","EXCL-PAIR-ROT","EXCL-GAP","EXCL-GAP-ROT","EXCL-MAX","EXCL-MAX-ROT"],sizes=[2,18,...Array(34).fill(10)];
function cmpRat(a,b){let x=a[0]*b[1],y=b[0]*a[1];A(Number.isSafeInteger(x)&&Number.isSafeInteger(y),"cross");return Math.sign(x-y)}
function tau(a,b){let s=0;for(let i=0;i<a.length;i++)for(let j=i+1;j<a.length;j++)s+=Math.sign(a[j]-a[i])*Math.sign(b[j]-b[i]);return s}
function bin5(s){return s<=-10?0:s<0?1:s===0?2:s<10?3:4}
function midr(a){return a.map(x=>2*a.filter(y=>y<x).length+a.filter(y=>y===x).length-1)}
function disp(a,b){let r=midr(a),s=midr(b),d=r.map((v,i)=>v-s[i]);A(sum(r)===56&&sum(s)===56&&sum(d)===0,"rank mass");return [sum(d.map(Math.abs)),sum(d.map(v=>v*v)),sum(d.map((v,i)=>(2*i-7)*v))]}
function localBin(j,x){return j===0?(x<=8?0:x<=16?1:x<=24?2:x<=40?3:4):j===1?(x<=16?0:x<=64?1:x<=144?2:x<=336?3:4):(x<=-28?0:x<0?1:x===0?2:x<28?3:4)}
function top(a,x){return +(2*a.filter(y=>y<x).length>=a.length)}
function cross(a,b){let d=a.slice(1).map((x,i)=>x-a[i]),e=b.slice(1).map((x,i)=>x-b[i]);return [sum(d.map((x,i)=>x*e[i])),sum(d.map((x,i)=>+(x===1)*e[i])),sum(d.map((x,i)=>+(x===-1)*e[i]))]}
function cb(x){return x<=-3?0:x<0?1:x===0?2:x<3?3:4}
function blocks(a,b){let m=a.map((v,i)=>+(v!==b[i])),r=[0,0],max=[0,0];for(let x of m){r[x]++;r[1-x]=0;max[x]=Math.max(max[x],r[x])}return [max[1],max[1]-max[0],sum(m.map((x,i)=>(2*i-7)*x))]}
function bb(j,x){return j===0?(x===0?0:x<=2?1:x<=4?2:x<=6?3:4):j===1?(x<=-4?0:x<0?1:x===0?2:x<4?3:4):(x<=-8?0:x<0?1:x===0?2:x<8?3:4)}
let blockDist=[0,0,0],blockFixtures=0;for(let i=0;i<256;i++)for(let k=0;k<256;k++){let a=Array.from({length:8},(_,j)=>(i>>j)&1),b=Array.from({length:8},(_,j)=>(k>>j)&1),d=blocks(a,b),r=blocks([...a].reverse(),[...b].reverse()),inv=blocks(a,b.map(x=>1-x)),rot=blocks(a,[...b.slice(1),b[0]]);A(eq(r,[d[0],d[1],-d[2]])&&inv[1]===-d[1]&&inv[2]===-d[2]&&eq(d,blocks(b,a)),"block symmetry");for(let j=0;j<3;j++)blockDist[j]+=bb(j,d[j])!==bb(j,rot[j]);blockFixtures++}
let fixtures=0,distinctions=0,absDifferences=0,dispDist=[0,0,0],crossDist=[0,0,0];for(let mask=0;mask<6561;mask++){let q=mask,v=[];for(let i=0;i<8;i++){v.push(q%3-1);q=Math.floor(q/3)}let b=v.map(z=>z+2),c=[...b.slice(1),b[0]],s=tau(v,b);A(s>=0&&s===tau(v.map(x=>3*x+4),b)&&s===tau([...v].reverse(),[...b].reverse()),"invariance");A(s===-tau(v,b.map(x=>-x)),"reflect");distinctions+=bin5(s)!==bin5(tau(v,c));absDifferences+=bin5(s)!==bin5(tau(v.map(Math.abs),b));let ds=disp(v,b),dr=disp(v,c),rev=disp([...v].reverse(),[...b].reverse()),swap=disp(b,v);A(eq(ds,[0,0,0]),"same rank");A(eq(dr,disp(v.map(x=>3*x+4),c)),"affine");A(eq(rev,[ds[0],ds[1],-ds[2]])&&eq(swap,[ds[0],ds[1],-ds[2]]),"symmetry identity");let rd=disp([...v].reverse(),[...c].reverse());A(eq(rd,[dr[0],dr[1],-dr[2]]),"joint reversal");for(let j=0;j<3;j++)dispDist[j]+=localBin(j,ds[j])!==localBin(j,dr[j]);let x=v.map(z=>top([-1,0,1,1],z)),y=c.map(z=>top([0,1,2,2],z)),z=cross(x,y),zz=cross([...x].reverse(),[...y].reverse());A(z[0]===z[1]-z[2]&&z[0]===zz[0]&&z[1]===-zz[2],"cross");A(top([1,2,3,4],3)===top([4,3,2,1],3),"rank");let zr=cross(x,[...y.slice(1),y[0]]);for(let j=0;j<3;j++)crossDist[j]+=cb(z[j])!==cb(zr[j]);fixtures++}

function exclusive(a,b){
 let q=a.map((x,j)=>x-b[j]),pair=0,gap=0,m=[0,0],last=-1;
 for(let j=0;j<q.length;j++){if(!q[j])continue;
   for(let i=0;i<j;i++)if(q[i]===-q[j])pair+=q[i];
   if(last>=0&&q[last]!==q[j]){let d=j-last;gap+=q[last]*d;let k=+(q[last]>0);m[k]=Math.max(m[k],d)}
   last=j;
 }
 return [pair,gap,m[1]-m[0]];
}
function eb(j,x){return j===0?(x<=-4?0:x<0?1:x===0?2:x<4?3:4):cb(x)}
let excFixtures=0,excDist=[0,0,0];
for(let mask=0;mask<6561;mask++){let q=mask,v=[];for(let i=0;i<8;i++){v.push(q%3-1);q=Math.floor(q/3)}let a=v.map(x=>+(x===1)),b=v.map(x=>+(x===-1)),e=exclusive(a,b),r=exclusive(a.slice().reverse(),b.slice().reverse()),s=exclusive(b,a),z=exclusive(a,[...b.slice(1),b[0]]);A(eq(r,e.map(x=>-x))&&eq(s,r)&&eq(exclusive(a,a),[0,0,0]),"exclusive symmetry");A(eq(exclusive([1,0,0,0],[0,0,0,1]),[1,3,3]),"two events");for(let j=0;j<3;j++)excDist[j]+=eb(j,e[j])!==eb(j,z[j]);excFixtures++}

function feat(rs,i){let v=Array.from({length:8},(_,j)=>ret(rs,i-7+j)),s=+(v[7]>0),n=sum(v.map(x=>+(x>0))), b=Array.from({length:8},(_,j)=>rs[i-7+j].v),lag=Array.from({length:8},(_,j)=>rs[i-14+j].v),change=Array.from({length:8},(_,j)=>Math.sign(rs[i-7+j].v-rs[i-8+j].v));
let rr=Array.from({length:8},(_,j)=>{let {h,l,o,c}=rs[i-7+j];A(l>0&&h>=Math.max(c,o)&&l<=Math.min(c,o),"OHLC");return [h-l,rs[i-8+j].c]});let ranks=rr.map(x=>rr.filter(y=>cmpRat(y,x)<0).length);
let code=(a,b)=>5*s+bin5(tau(a,b));
let d=disp(v,b),dr=disp(v,[...b.slice(1),b[0]]),dl=(j,x)=>5*s+localBin(j,x[j]);let pr=Array.from({length:8},(_,j)=>{let k=i-7+j;return top(Array.from({length:16},(_,t)=>ret(rs,k-16+t)),v[j])}),vr=Array.from({length:8},(_,j)=>{let k=i-7+j;return top(rs.slice(k-16,k).map(z=>z.v),b[j])}),cr=cross(pr,vr),rot=cross(pr,[...vr.slice(1),vr[0]]);let er=exclusive(pr,vr),et=exclusive(pr,[...vr.slice(1),vr[0]]);return [s,9*s+n,code(v,b),code(v.map(Math.abs),b),code(v.map(Math.sign),b),code([0,1,2,3,4,5,6,7],b),code(v,[...b.slice(1),b[0]]),code(v,lag),code(v,[...b].reverse()),code(v,ranks),code(v,change),code(v.map(Math.abs),change),dl(0,d),dl(0,dr),dl(1,d),dl(1,dr),dl(2,d),dl(2,dr),...cr.flatMap((z,j)=>[5*s+cb(z),5*s+cb(rot[j])]),...blocks(pr,vr).flatMap((z,j)=>[5*s+bb(j,z),5*s+bb(j,blocks(pr,[...vr.slice(1),vr[0]])[j])]),...er.flatMap((z,j)=>[5*s+eb(j,z),5*s+eb(j,et[j])])]}
let cases=[],prefix=0;for(let i=32;i<rows.length-1;i++){let v=feat(rows,i);A(v.every((x,j)=>Number.isInteger(x)&&x>=0&&x<sizes[j]),"code");if(i%31===0){A(eq(feat(rows.slice(0,i+1),i),v),"prefix");prefix++}cases.push({d:rows[i+1].d,y:+(rows[i+1].c>rows[i].c),v})}
function rng(seed){return()=>{seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return(seed>>>0)/4294967296}}
function fit(tr,j){let n=[0,0],c=Array.from({length:2},()=>Array(sizes[j]).fill(0));for(let z of tr){n[z.y]++;c[z.y][z.v[j]]++}A(c.every((a,y)=>sum(a)===n[y]),"mass");return {c,v:c[0].map((x,k)=>+((c[1][k]+4/sizes[j])/(n[1]+4)>(x+4/sizes[j])/(n[0]+4)))}}
const supported=(f,k)=>Math.min(f.c[0][k],f.c[1][k])>=5;
let windows=[];for(let lo=2015;lo<=2020;lo++){const hi=lo===2020?2022:lo+1,bound=Date.UTC(lo-1,0,1),start=Date.UTC(lo,0,1),end=Date.UTC(hi,0,1),tr=cases.filter(x=>x.d<bound),cal=cases.filter(x=>x.d>=bound&&x.d<start),te=cases.filter(x=>x.d>=start&&x.d<end);A(tr.at(-1).d<cal[0].d&&cal.at(-1).d<te[0].d,"split");let fitters=names.map((_,j)=>fit(tr,j)),cf=names.map((_,j)=>fit(cal,j)),y=te.map(z=>z.y),n=y.length,cls=[y.filter(x=>x===0).length,y.filter(x=>x===1).length],rd=rng(20261229+lo),ix=y.map((_,i)=>i),boots=Array.from({length:1000},()=>{let ii=[];while(ii.length<n){let k=Math.floor(rd()*n);for(let j=0;j<30&&ii.length<n;j++)ii.push((k+j)%n)}let ns=[0,0],a=new Float64Array(n);for(let i of ii){a[i]++;ns[y[i]]++}A(ns.every(x=>x>0),"nonexistent class");for(let i=0;i<n;i++)a[i]/=2*ns[y[i]];return a});
let ba=d=>d.reduce((a,x,i)=>a+x/(2*cls[y[i]]),0),score=d=>ba(d.map((v,i)=>+(v===y[i])));
function lower(dd){return boots.map(w=>dd.reduce((s,v,i)=>s+w[i]*v,0)).sort((a,b)=>a-b)[50]}
function cmp(a,b){let dd=a.map((v,i)=>+(v===y[i])- +(b[i]===y[i])),pos=ix.filter(i=>dd[i]===1),neg=ix.filter(i=>dd[i]===-1);return{delta:ba(dd),lower:lower(dd),repairs:pos.length,harms:neg.length,flips:pos.length+neg.length,byClass:[0,1].map(k=>({R:pos.filter(i=>y[i]===k).length,D:neg.filter(i=>y[i]===k).length}))}}
let pred=names.map((_,j)=>te.map(z=>j<2||supported(fitters[j],z.v[j])?fitters[j].v[z.v[j]]:fitters[0].v[z.v[0]]));
let result=names.map((name,j)=>{if(j<2)return{name,ba:score(pred[j])};let cells=new Map();for(let i=0;i<n;i++){let k=te[i].v[j],a=cells.get(k)||[0,0,0];a[y[i]]++;a[2]+=+(pred[0][i]===y[i])/(2*cls[y[i]]);cells.set(k,a)}let oracle=0,dual=0,cover=0,coverDual=0;for(let [k,c] of cells){let best=Math.max(c[0]/(2*cls[0]),c[1]/(2*cls[1]));oracle+=best;let ok=supported(fitters[j],k),d=ok&&supported(cf[j],k);cover+=ok?c[0]+c[1]:0;coverDual+=d?c[0]+c[1]:0;dual+=d?best:c[2]}A(dual<=oracle+1e-12,"ceiling");return{name,ba:score(pred[j]),absoluteLower:lower(pred[j].map((v,i)=>+(v===y[i]))),vsLAST:cmp(pred[j],pred[0]),vsCOUNT:cmp(pred[j],pred[1]),vsSIGNED:cmp(pred[j],pred[2]),vsABS:cmp(pred[j],pred[3]),vsROT:cmp(pred[j],pred[6]),vsMatchedRotation:j>=18?cmp(pred[j],pred[j%2===0?j+1:j-1]):null,cover,coverDual,oracle,dual,differentCodeFromSIGNED:te.filter(z=>z.v[j]!==z.v[2]).length,unseen:te.filter(z=>sum(fitters[j].c.map(a=>a[z.v[j]]))===0).length}});windows.push({lo,hi,n,train:tr.length,cal:cal.length,cls,result})}
return{excFixtures,excDist,blockFixtures,blockDist,fixtures,distinctions,absDifferences,dispDist,crossDist,prefix,windows}}
if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(run(require("fs").readFileSync(process.argv[2],"utf8")),null,2));

