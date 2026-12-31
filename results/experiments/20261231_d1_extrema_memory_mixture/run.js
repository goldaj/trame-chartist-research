function run(raw){
const A=(x,m)=>{if(!x)throw Error(m)},eq=(x,y)=>JSON.stringify(x)===JSON.stringify(y);
let hash=0xcbf29ce484222325n;for(let i=0;i<raw.length;i++)hash=((hash^BigInt(raw.charCodeAt(i)))*0x100000001b3n)&0xffffffffffffffffn;A(hash.toString(16)==="8bc16902c74ab2e0","hash");
const rows=raw.trimEnd().split("\n").slice(1).map(l=>{let a=l.split(",");return {d:Date.parse(a[0].replace(" ","T")),o:Math.round(Number(a[1])*100),h:Math.round(Number(a[2])*100),l:Math.round(Number(a[3])*100),c:Math.round(Number(a[4])*100)}});
A(rows.length===3653&&rows[0].d===Date.UTC(2012,0,1)&&rows.at(-1).d===Date.UTC(2021,11,31),"dates");A(rows.every((r,i)=>Number.isSafeInteger(r.c)&&r.c>0&&(!i||r.d-rows[i-1].d===86400000)),"grid");
const sum=x=>x.reduce((a,b)=>a+b,0),ret=(rs,i)=>{let diff=rs[i].c-rs[i-1].c,q=Math.round(Math.abs(diff)*1e6/rs[i-1].c);return Math.sign(diff)*Math.max(diff===0?0:1,q)};
const names=["LAST","COUNT8","TAU-SIGNED","TAU-ABS","TAU-SIGN","TAU-BODY","TAU-ROT","TAU-LAG7","TAU-REV","TAU-LEVEL","TAU-CHANGE","TAU-LOC","RANGE-L1","RANGE-L1-ROT","RANGE-L2","RANGE-L2-ROT","ABS-L1","ABS-L1-ROT","AGE","AGE-ROT","ENTRY-AGE","ENTRY-AGE-ROT","EXIT-AGE","EXIT-AGE-ROT","THIRD-MOVE","THIRD-MOVE-ROT","THIRD-RESIDE","THIRD-RESIDE-ROT","THIRD-CROSS","THIRD-CROSS-ROT","PRIOR-SHIFT","PRIOR-SHIFT-ROT","PRIOR-CLOSEOUT","PRIOR-CLOSEOUT-ROT","PRIOR-REJECT","PRIOR-REJECT-ROT","MID-CENTER","MID-CENTER-ROT","MID-RESID","MID-RESID-ROT","MID-CONFLICT","MID-CONFLICT-ROT","GAP-SIGN","GAP-SIGN-ROT","BODY-SIGN","BODY-SIGN-ROT","GAP-BODY-CONFLICT","GAP-BODY-CONFLICT-ROT","BODY-REUSE","BODY-REUSE-ROT","RANGE-REUSE","RANGE-REUSE-ROT","REUSE-DISPARITY","REUSE-DISPARITY-ROT","TAIL-LEADS-BODY","TAIL-LEADS-BODY-ROT","BODY-LEADS-TAIL","BODY-LEADS-TAIL-ROT","TAIL-BODY-NET","TAIL-BODY-NET-ROT","JOINT-LEADS","JOINT-LEADS-ROT","JOINT-TAIL-REUSE","JOINT-TAIL-REUSE-ROT","JOINT-NET-GAP","JOINT-NET-GAP-ROT","EXTREMA-HIGH","EXTREMA-HIGH-ROT","EXTREMA-LOW","EXTREMA-LOW-ROT","EXTREMA-ORDER","EXTREMA-ORDER-ROT"],sizes=[2,18,...Array(58).fill(10),...Array(6).fill(50),...Array(6).fill(10)];
function cmpRat(a,b){let x=a[0]*b[1],y=b[0]*a[1];A(Number.isSafeInteger(x)&&Number.isSafeInteger(y),"cross");return Math.sign(x-y)}
function tau(a,b){let s=0;for(let i=0;i<a.length;i++)for(let j=i+1;j<a.length;j++)s+=Math.sign(a[j]-a[i])*cmpRat(b[j],b[i]);return s}
function bin5(s){return s<=-10?0:s<0?1:s===0?2:s<10?3:4}
function midr(a,cmp){return a.map(x=>2*a.filter(y=>cmp(y,x)<0).length+a.filter(y=>cmp(y,x)===0).length-1)}
function disp(a,b){let r=midr(a,(x,y)=>Math.sign(x-y)),s=midr(b,cmpRat),d=r.map((v,i)=>v-s[i]);A(sum(r)===56&&sum(s)===56&&sum(d)===0,"rank mass");return [sum(d.map(Math.abs)),sum(d.map(v=>v*v))]}
function localBin(j,x){return j===0?(x<=8?0:x<=16?1:x<=24?2:x<=40?3:4):(x<=16?0:x<=64?1:x<=144?2:x<=336?3:4)}
function top(a,x,cmp){return +(2*a.filter(y=>cmp(y,x)<0).length>=a.length)}
function ages(a){let d=[8,8,8];for(let j=1;j<a.length;j++){let v=a[j]-a[j-1];if(v){d[0]=a.length-1-j;d[v>0?1:2]=d[0]}}return d}
function ageDiff(a,b){return ages(a).map((v,j)=>v-ages(b)[j])}
function ab(x){return x<=-3?0:x<0?1:x===0?2:x<3?3:4}
let fixtures=0,distinctions=0,dispDist=[0,0],ageDist=[0,0,0];for(let mask=0;mask<6561;mask++){let q=mask,v=[];for(let i=0;i<8;i++){v.push(q%3-1);q=Math.floor(q/3)}let b=v.map((z,i)=>[z+2,1]),c=[...b.slice(1),b[0]],s=tau(v,b);A(s>=0&&s===tau(v.map(x=>3*x+4),b)&&s===tau([...v].reverse(),[...b].reverse()),"invariance");A(s===-tau(v,b.map(([x,y])=>[-x,y])),"reflect");distinctions+=bin5(s)!==bin5(tau(v,c));let ds=disp(v,b),dr=disp(v,c);A(eq(ds,[0,0]),"same rank");A(eq(dr,disp(v.map(x=>3*x+4),c)),"affine");A(eq(dr,disp([...v].reverse(),[...c].reverse())),"joint reversal");A(eq(dr,disp(v,c.map(([x,y])=>[3*x,3*y]))),"fraction scale");for(let j=0;j<2;j++)dispDist[j]+=localBin(j,ds[j])!==localBin(j,dr[j]);let x=v.map(z=>top([-1,0,1,1],z,(x,y)=>Math.sign(x-y))),y=c.map(z=>top([[0,1],[1,1],[2,1],[2,1]],z,cmpRat)),ad=ageDiff(x,y),sw=ageDiff(y,x),rd=ageDiff(x,[...y.slice(1),y[0]]);A(eq(ad,sw.map(z=>-z))&&eq(ages(Array(8).fill(0)),[8,8,8]),"ages");A(eq(ages([0,0,0,0,1,1,0,0]),[1,3,1]),"fixture");for(let j=0;j<3;j++)ageDist[j]+=ab(ad[j])!==ab(rd[j]);fixtures++}

function third(p,l,h){let r=h-l;A(r>=0&&p>=l&&p<=h,"bounds");return r===0?1:3*(p-l)<r?0:3*(p-l)>2*r?2:1}
function endings(a,b){return [sum(a.map((x,j)=>Math.sign(b[j]-x))),sum(a.map((x,j)=>x===b[j]?x-1:0)),sum(a.map((x,j)=>Math.abs(x-b[j])===2?Math.sign(b[j]-x):0))]}
let endFixtures=0,endDist=[0,0,0];for(let mask=0;mask<6561;mask++){let q=mask,v=[];for(let i=0;i<8;i++){v.push(q%3);q=Math.floor(q/3)}let a=v,b=[v[2],v[5],v[1],v[7],v[0],v[4],v[6],v[3]],e=endings(a,b),r=endings(a,[...b.slice(1),b[0]]);A(eq(e,endings([...a].reverse(),[...b].reverse())),"joint reversal");A(eq(e,endings(a.map(x=>2-x),b.map(x=>2-x)).map(x=>-x)),"reflection");A(eq(endings(a,a),[0,sum(a.map(x=>x-1)),0]),"same");A(third(1,0,3)===1&&third(2,0,3)===1&&third(1,1,1)===1&&third(0,0,3)===0&&third(3,0,3)===2,"third boundary");for(let j=0;j<3;j++)endDist[j]+=ab(e[j])!==ab(r[j]);endFixtures++}

function trans(prev,curr){let {l:L,h:H}=prev,{l,h,c}=curr;A(L<=H&&l<=c&&c<=h,"interval");let up=h>H,down=l<L,inside=L<=c&&c<=H;return [h>H&&l>L?1:h<H&&l<L?-1:0,c>H?1:c<L?-1:0,inside&&up&&!down?1:inside&&down&&!up?-1:0]}
function contrast(v){return sum(v.slice(4))-sum(v.slice(0,4))}
let priorFixtures=0,priorDist=0;
for(let mask=0;mask<6561;mask++){let t=mask,v=[];for(let i=0;i<8;i++){v.push(t%3-1);t=Math.floor(t/3)}let z=contrast(v);A(contrast(v.slice().reverse())===-z&&contrast(v.map(x=>-x))===-z,"contrast symmetry");priorDist+=ab(z)!==ab(contrast([...v.slice(1),v[0]]));priorFixtures++}
let geometryFixtures=0;
for(let L=-2;L<=2;L++)for(let H=L;H<=2;H++)for(let l=-2;l<=2;l++)for(let h=l;h<=2;h++)for(let c=l;c<=h;c++){let a={l:L,h:H},b={l,h,c},v=trans(a,b);A(eq(trans({l:3*L+7,h:3*H+7},{l:3*l+7,h:3*h+7,c:3*c+7}),v),"positive affine");A(eq(trans({l:-H,h:-L},{l:-h,h:-l,c:-c}),v.map(x=>-x)),"reflection");A(v[2]===0||v[1]===0,"reject inside");A(v.every(x=>[-1,0,1].includes(x)),"alphabet");geometryFixtures++}

function midPair(a,b){let center=b.h+b.l-a.h-a.l, residual=2*(b.c-a.c)-center, delta=2*(b.c-a.c);A(center+residual===delta,"decomposition");return [Math.sign(center),Math.sign(residual),center*residual<0?Math.sign(delta):0]}
let midFixtures=0,midDist=[0,0,0],midCounts=[0,0,0];
for(let L=-2;L<=2;L++)for(let H=L;H<=2;H++)for(let C=L;C<=H;C++)for(let l=-2;l<=2;l++)for(let h=l;h<=2;h++)for(let c=l;c<=h;c++){let a={l:L,h:H,c:C},b={l,h,c},v=midPair(a,b),aff=x=>({l:3*x.l+7,h:3*x.h+7,c:3*x.c+7}),rev=x=>({l:-x.h,h:-x.l,c:-x.c});A(eq(v,midPair(aff(a),aff(b))),"mid affine");A(eq(v.map(x=>-x),midPair(rev(a),rev(b))),"mid reflection");A(eq(v.map(x=>-x),midPair(b,a)),"swap");A(eq(midPair(a,a),[0,0,0]),"same");midFixtures++}
for(let mask=0;mask<6561;mask++){let t=mask,v=[];for(let i=0;i<8;i++){v.push(t%3-1);t=Math.floor(t/3)}let z=contrast(v);A(contrast(v.slice().reverse())===-z&&contrast(v.map(x=>-x))===-z,"mid contrast symmetry");midDist[0]+=ab(z)!==ab(contrast([...v.slice(1),v[0]]));}
function gapBody(a,b){let g=b.o-a.c,u=b.c-b.o;A(g+u===b.c-a.c,"additivity");return [Math.sign(g),Math.sign(u),g*u<0?Math.sign(g):0]}
let gapFixtures=0,gapWords=0,gapDist=0;
for(let C=-2;C<=2;C++)for(let o=-2;o<=2;o++)for(let c=-2;c<=2;c++){let a={c:C},b={o,c},z=gapBody(a,b);A(eq(z,gapBody({c:3*C+5},{o:3*o+5,c:3*c+5})),"affine");A(eq(z.map(x=>-x),gapBody({c:-C},{o:-o,c:-c})),"reflection");A(z[2]===0||z[0]===-z[1],"conflict");gapFixtures++}
for(let mask=0;mask<6561;mask++){let t=mask,v=[];for(let i=0;i<8;i++){v.push(t%3-1);t=Math.floor(t/3)}let z=contrast(v);A(contrast(v.slice().reverse())===-z,"reverse");gapDist+=ab(z)!==ab(contrast([...v.slice(1),v[0]]));gapWords++}

function overlap(x,y){return Math.max(0,Math.min(x[1],y[1])-Math.max(x[0],y[0]))}
function intrareuse(a,b){
  let x=[Math.min(a.o,a.c),Math.max(a.o,a.c)],y=[Math.min(b.o,b.c),Math.max(b.o,b.c)],rb=[b.l,b.h],ra=[a.l,a.h],u=y[1]-y[0],v=rb[1]-rb[0];
  let p=u?[overlap(x,y),u]:[1,2],q=v?[overlap(ra,rb),v]:[1,2];
  A(p[0]>=0&&p[0]<=p[1]&&q[0]>=0&&q[0]<=q[1],"overlap fraction");
  let bkt=([m,d])=>3*m<d?-1:3*m>2*d?1:0;
  return [bkt(p),bkt(q),cmpRat(p,q)]
}
function reuseWords(bs,ns,z){return [sum(z.map((v,i)=>bs[i]*v[0])),sum(z.map((v,i)=>ns[i]*v[1])),sum(z.map((v,i)=>bs[i]*v[2]))]}
let reuseGeometry=0,reuseFixtures=0,reuseDiff=[0,0,0];
let candles=[];for(let l=-1;l<=1;l++)for(let h=l;h<=1;h++)for(let o=l;o<=h;o++)for(let c=l;c<=h;c++)candles.push({l,h,o,c});
for(let a of candles)for(let b of candles){let z=intrareuse(a,b),aff=x=>({l:3*x.l+7,h:3*x.h+7,o:3*x.o+7,c:3*x.c+7}),rev=x=>({l:-x.h,h:-x.l,o:-x.o,c:-x.c});A(eq(z,intrareuse(aff(a),aff(b)))&&eq(z,intrareuse(rev(a),rev(b))),"reuse invariance");reuseGeometry++}
for(let mask=0;mask<6561;mask++){let t=mask,v=[];for(let i=0;i<8;i++){v.push(t%3-1);t=Math.floor(t/3)}let z=v.map((x,j)=>[x,v[(j+3)%8],Math.sign(x-v[(j+3)%8])]),b=v,n=v.slice().reverse(),a=reuseWords(b,n,z),rot=reuseWords(b,n,[...z.slice(1),z[0]]);A(eq(a,reuseWords(b.slice().reverse(),n.slice().reverse(),z.slice().reverse())),"joint order");A(eq(a.map(x=>-x),reuseWords(b.map(x=>-x),n.map(x=>-x),z)),"sign reflection");for(let j=0;j<3;j++)reuseDiff[j]+=ab(a[j])!==ab(rot[j]);reuseFixtures++}

function tailVote(r){let u=r.h-Math.max(r.o,r.c),l=Math.min(r.o,r.c)-r.l;A(u>=0&&l>=0,"wick");return Math.sign(l-u)}
function tailCross(a,b){let lead=0,lag=0;for(let i=1;i<a.length;i++){lead+=a[i-1]*b[i];lag+=b[i-1]*a[i]}return[lead,lag,lead-lag]}
let tailGeometry=0,tailWords=0,tailDist=[0,0,0];
for(let r of candles){let f=x=>({o:3*x.o+7,c:3*x.c+7,l:3*x.l+7,h:3*x.h+7}),rev=x=>({o:-x.o,c:-x.c,l:-x.h,h:-x.l});A(tailVote(f(r))===tailVote(r)&&tailVote(rev(r))===-tailVote(r),"tail invariance");tailGeometry++}
for(let mask=0;mask<6561;mask++){let t=mask,a=[];for(let i=0;i<8;i++){a.push(t%3-1);t=Math.floor(t/3)}let b=[a[2],a[5],a[1],a[7],a[0],a[4],a[6],a[3]],x=tailCross(a,b),y=tailCross(a,[...b.slice(1),b[0]]);A(eq(x,tailCross(a.map(z=>-z),b.map(z=>-z))),"joint reflection");let v=tailCross(b,a);A(eq(v,[x[1],x[0],-x[2]]),"swap");A(eq(v,tailCross([...a].reverse(),[...b].reverse())),"time reversal");for(let j=0;j<3;j++)tailDist[j]+=ab(x[j])!==ab(y[j]);tailWords++}
function joint(s,x,y){return 25*s+5*ab(x)+ab(y)}
let jointFixtures=0,jointDistinct=[0,0,0];
for(let mask=0;mask<6561;mask++){let t=mask,a=[];for(let i=0;i<8;i++){a.push(t%3-1);t=Math.floor(t/3)}let b=[a[2],a[5],a[1],a[7],a[0],a[4],a[6],a[3]],x=tailCross(a,b),y=tailCross(a,[...b.slice(1),b[0]]),v=contrast(b),vr=contrast([...b.slice(1),b[0]]),k=+(a[7]>0),pairs=[[x[0],x[1]],[x[0],v],[x[2],v]],rots=[[x[0],y[1]],[x[0],vr],[x[2],vr]];for(let j=0;j<3;j++){let [p,q]=pairs[j],z=joint(k,p,q);A(Math.floor(z/25)===k&&Math.floor(z%25/5)===ab(p)&&z%5===ab(q),"joint decode");jointDistinct[j]+=z!==joint(k,...rots[j])}jointFixtures++}
function lastMax(a){return a.lastIndexOf(Math.max(...a))}
function lastMin(a){return a.lastIndexOf(Math.min(...a))}
function clock(a,b,d){
 let pc=lastMax(a),tc=lastMin(a),ph=lastMax(b),tl=lastMin(d);
 return [pc-ph,tc-tl,(pc-tc)-(ph-tl)]
}
let clockFixtures=0,clockDist=[0,0,0];
for(let mask=0;mask<6561;mask++){let t=mask,a=[];for(let i=0;i<8;i++){a.push(t%3-1);t=Math.floor(t/3)}let b=a.map((x,i)=>x+Math.abs(a[(i+3)%8])),d=a.map((x,i)=>x-Math.abs(a[(i+5)%8])),x=clock(a,b,d),r=clock(a,[...b.slice(1),b[0]],[...d.slice(1),d[0]]);let aff=z=>z.map(v=>3*v+7),neg=z=>z.map(v=>-v);A(eq(x,clock(aff(a),aff(b),aff(d))),"clock affine");A(eq(clock(neg(a),neg(d),neg(b)),[x[1],x[0],-x[2]]),"clock reflection");A(eq(clock(a,a,a),[0,0,0]),"clock equal");for(let j=0;j<3;j++)clockDist[j]+=ab(x[j])!==ab(r[j]);clockFixtures++}
function feat(rs,i){let v=Array.from({length:8},(_,j)=>ret(rs,i-7+j)),s=+(v[7]>0),n=sum(v.map(x=>+(x>0)));let measure=(j,k)=>{let {h,l,o,c}=rs[j];let R=h-l;A(l>0&&h>=Math.max(c,o)&&l<=Math.min(c,o),"OHLC");return k==="LOC"?(R?[c-l,R]:[1,2]):k==="BODY"?[Math.abs(c-o),rs[j-1].c]:k==="LEVEL"?[R,1]:[R,rs[j-1].c]};
let b=Array.from({length:8},(_,j)=>measure(i-7+j,"RANGE")),body=Array.from({length:8},(_,j)=>measure(i-7+j,"BODY")),lag=Array.from({length:8},(_,j)=>measure(i-14+j,"RANGE")),lev=Array.from({length:8},(_,j)=>measure(i-7+j,"LEVEL")),loc=Array.from({length:8},(_,j)=>measure(i-7+j,"LOC")),change=Array.from({length:8},(_,j)=>[cmpRat(measure(i-7+j,"RANGE"),measure(i-8+j,"RANGE")),1]);
let code=(a,b)=>5*s+bin5(tau(a,b));
let br=[...b.slice(1),b[0]],d=disp(v,b),dr=disp(v,br),a=disp(v.map(Math.abs),b),ar=disp(v.map(Math.abs),br),dl=(j,x)=>5*s+localBin(j,x[j]);let pr=Array.from({length:8},(_,j)=>{let k=i-7+j;return top(Array.from({length:16},(_,t)=>ret(rs,k-16+t)),v[j],(x,y)=>Math.sign(x-y))}),vr=Array.from({length:8},(_,j)=>{let k=i-7+j;return top(Array.from({length:16},(_,t)=>measure(k-16+t,"RANGE")),b[j],cmpRat)}),ag=ageDiff(pr,vr),rot=ageDiff(pr,[...vr.slice(1),vr[0]]);let ostate=Array.from({length:8},(_,j)=>{let r=rs[i-7+j];return third(r.o,r.l,r.h)}),cstate=Array.from({length:8},(_,j)=>{let r=rs[i-7+j];return third(r.c,r.l,r.h)}),ee=endings(ostate,cstate),er=endings(ostate,[...cstate.slice(1),cstate[0]]),vpr=Array.from({length:8},(_,j)=>trans(rs[i-8+j],rs[i-7+j])),vp=Array.from({length:3},(_,k)=>vpr.map(z=>z[k])),mp=Array.from({length:8},(_,j)=>midPair(rs[i-8+j],rs[i-7+j])),mv=Array.from({length:3},(_,k)=>mp.map(z=>z[k])),gg=Array.from({length:8},(_,j)=>gapBody(rs[i-8+j],rs[i-7+j])),gv=Array.from({length:3},(_,k)=>gg.map(z=>z[k])),zz=Array.from({length:8},(_,j)=>intrareuse(rs[i-8+j],rs[i-7+j])),bs=Array.from({length:8},(_,j)=>Math.sign(rs[i-7+j].c-rs[i-7+j].o)),ns=v.map(Math.sign),ur=reuseWords(bs,ns,zz),ut=reuseWords(bs,ns,[...zz.slice(1),zz[0]]),tw=Array.from({length:8},(_,j)=>tailVote(rs[i-7+j])),tc=tailCross(tw,bs),tt=tailCross(tw,[...bs.slice(1),bs[0]]),cs=rs.slice(i-7,i+1).map(z=>z.c),hs=rs.slice(i-7,i+1).map(z=>z.h),ls=rs.slice(i-7,i+1).map(z=>z.l),ck=clock(cs,hs,ls),cr=clock(cs,[...hs.slice(1),hs[0]],[...ls.slice(1),ls[0]]);return [s,9*s+n,code(v,b),code(v.map(Math.abs),b),code(v.map(Math.sign),b),code(v,body),code(v,[...b.slice(1),b[0]]),code(v,lag),code(v,[...b].reverse()),code(v,lev),code(v,change),code(v,loc),dl(0,d),dl(0,dr),dl(1,d),dl(1,dr),dl(0,a),dl(0,ar),...ag.flatMap((z,j)=>[5*s+ab(z),5*s+ab(rot[j])]),...ee.flatMap((z,j)=>[5*s+ab(z),5*s+ab(er[j])]),...vp.flatMap(z=>[5*s+ab(contrast(z)),5*s+ab(contrast([...z.slice(1),z[0]]))]),...mv.flatMap(z=>[5*s+ab(contrast(z)),5*s+ab(contrast([...z.slice(1),z[0]]))]),...gv.flatMap(z=>[5*s+ab(contrast(z)),5*s+ab(contrast([...z.slice(1),z[0]]))]),...ur.flatMap((z,j)=>[5*s+ab(z),5*s+ab(ut[j])]),...tc.flatMap((z,j)=>[5*s+ab(z),5*s+ab(tt[j])]),joint(s,tc[0],tc[1]),joint(s,tc[0],tt[1]),joint(s,tc[0],ur[0]),joint(s,tc[0],ut[0]),joint(s,tc[2],contrast(gv[0])),joint(s,tc[2],contrast([...gv[0].slice(1),gv[0][0]])),...ck.flatMap((z,j)=>[5*s+ab(z),5*s+ab(cr[j])])]}
let cases=[],prefix=0;for(let i=32;i<rows.length-1;i++){let v=feat(rows,i);A(v.every((x,j)=>Number.isInteger(x)&&x>=0&&x<sizes[j]),"code");if(i%31===0){A(eq(feat(rows.slice(0,i+1),i),v),"prefix");prefix++}cases.push({d:rows[i+1].d,y:+(rows[i+1].c>rows[i].c),v})}
function rng(seed){return()=>{seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return(seed>>>0)/4294967296}}
function fit(tr,j){let n=[0,0],c=Array.from({length:2},()=>Array(sizes[j]).fill(0));for(let z of tr){n[z.y]++;c[z.y][z.v[j]]++}A(c.every((a,y)=>sum(a)===n[y]),"mass");return {c,v:c[0].map((x,k)=>+((c[1][k]+4/sizes[j])/(n[1]+4)>(x+4/sizes[j])/(n[0]+4)))}}
const supported=(f,k)=>Math.min(f.c[0][k],f.c[1][k])>=5;
// Frozen parent features; only four causal arms considered, no artificial rotation used in scoring.
const js=[0,1,66,68,70];
function online(past,te,j,limit){
 let queue=past.slice(limit?Math.max(0,past.length-limit):0),n=[0,0],c=[Array(sizes[j]).fill(0),Array(sizes[j]).fill(0)],b=[0,0],base=[[0,0],[0,0]];
 function inc(z,d){n[z.y]+=d;c[z.y][z.v[j]]+=d;b[z.y]+=d;base[z.y][z.v[0]]+=d}
 for(let z of queue)inc(z,1);
 let pred=[],support=0,updates=0;
 const choose=(C,N,k,K)=>{let a=(C[1][k]+4/K)/(N[1]+4),b=(C[0][k]+4/K)/(N[0]+4);return a/(a+b)};
 for(let z of te){
   A(queue.at(-1).d<z.d,"future in training");
   const k=z.v[j],ok=j<2||Math.min(c[0][k],c[1][k])>=5;
   pred.push(ok?choose(c,n,k,sizes[j]):choose(base,b,z.v[0],2));support+=ok;
   // Exactly one observed label appended after that origin was scored.
   inc(z,1);queue.push(z);updates++;
   if(limit&&queue.length>limit){inc(queue.shift(),-1)}
   A(sum(n)===queue.length&&c.every((a,y)=>sum(a)===n[y]),"counts");
 }
 return {pred,support,updates};
}
let windows=[];
for(let lo=2015;lo<=2020;lo++){
 const hi=lo===2020?2022:lo+1,bound=Date.UTC(lo-1,0,1),start=Date.UTC(lo,0,1),end=Date.UTC(hi,0,1);
 const tr=cases.filter(x=>x.d<bound),cal=cases.filter(x=>x.d>=bound&&x.d<start),te=cases.filter(x=>x.d>=start&&x.d<end);A(tr.at(-1).d<cal[0].d&&cal.at(-1).d<te[0].d,"split");
 let fitters=names.map((_,j)=>fit(tr,j)),y=te.map(z=>z.y),n=y.length,cls=[y.filter(x=>x===0).length,y.filter(x=>x===1).length],rd=rng(20261229+lo),ix=y.map((_,i)=>i),boots=Array.from({length:1000},()=>{let ii=[];while(ii.length<n){let k=Math.floor(rd()*n);for(let j=0;j<30&&ii.length<n;j++)ii.push((k+j)%n)}let ns=[0,0],a=new Float64Array(n);for(let i of ii){a[i]++;ns[y[i]]++}A(ns.every(x=>x>0),"nonexistent class");for(let i=0;i<n;i++)a[i]/=2*ns[y[i]];return a});
 let ba=d=>d.reduce((a,x,i)=>a+x/(2*cls[y[i]]),0),score=d=>ba(d.map((v,i)=>+(v===y[i])));
 function lower(dd){return boots.map(w=>dd.reduce((s,v,i)=>s+w[i]*v,0)).sort((a,b)=>a-b)[50]}
 function cmp(a,b){let dd=a.map((v,i)=>+(v===y[i])- +(b[i]===y[i])),pos=ix.filter(i=>dd[i]===1),neg=ix.filter(i=>dd[i]===-1);return{delta:ba(dd),lower:lower(dd),repairs:pos.length,harms:neg.length,flips:pos.length+neg.length,byClass:[0,1].map(k=>({R:pos.filter(i=>y[i]===k).length,D:neg.filter(i=>y[i]===k).length}))}}
 const past=[...tr,...cal];
 let on=[0,365].map(L=>js.map(j=>online(past,te,j,L)));
 let bin=p=>p.map(x=>+(x>.5)),mix=(a,b,w)=>a.map((x,i)=>(1-w)*x+w*b[i]);
 function loss(p){A(p.every(x=>x>0&&x<1),"probability");return [p.map((x,i)=>(x-y[i])**2),p.map((x,i)=>-Math.log(y[i]?x:1-x))]}
 function proper(a,b){let [ar,al]=loss(a),[br,bl]=loss(b),d=br.map((x,i)=>x-ar[i]),e=bl.map((x,i)=>x-al[i]);return {brierGain:ba(d),brierLower:lower(d),logGain:ba(e),logLower:lower(e),probMAD:sum(a.map((x,i)=>Math.abs(x-b[i])))/n}}
 let parent=[];
 for(let k=0;k<js.length;k++){
  parent.push({name:names[js[k]],expand:score(bin(on[0][k].pred)),roll:score(bin(on[1][k].pred))});
  for(let i=0;i<2;i++){
   let p=on[i][k].pred,alt={...te[0],y:1-te[0].y};A(online(past,[alt],js[k],i?365:0).pred[0]===p[0],"label leakage");
   let pre=online(past,te.slice(0,37),js[k],i?365:0);A(eq(pre.pred,p.slice(0,37)),"prequential prefix");
  }
 }
 let result=[];
 for(let w of [.25,.5,.75]){
   let M=js.map((j,k)=>mix(on[0][k].pred,on[1][k].pred,w)),b=M.map(bin);
   for(let k=0;k<js.length;k++){let p=M[k],a=on[0][k].pred,r=on[1][k].pred,q=b[k],[bl,nl]=loss(p);
     A(p.every((v,i)=>v>=Math.min(a[i],r[i])-1e-12&&v<=Math.max(a[i],r[i])+1e-12),"convex");
     result.push({name:names[js[k]],weight:w,ba:score(q),absoluteLower:lower(q.map((v,i)=>+(v===y[i]))),brier:ba(bl),logloss:ba(nl),vsExpand:cmp(q,bin(a)),vsRoll:cmp(q,bin(r)),vsLAST:cmp(q,b[0]),vsCOUNT:cmp(q,b[1]),properExpand:proper(p,a),properRoll:proper(p,r),properLAST:proper(p,M[0]),properCOUNT:proper(p,M[1])});
   }
 }
 windows.push({lo,hi,n,train:tr.length,cal:cal.length,cls,parent,result});
}
return {clockFixtures,clockDist,jointFixtures,jointDistinct,tailGeometry,tailWords,tailDist,reuseGeometry,reuseFixtures,reuseDiff,gapFixtures,gapWords,gapDist,midFixtures,midDist,priorFixtures,priorDist,geometryFixtures,fixtures,distinctions,dispDist,ageDist,endFixtures,endDist,prefix,windows}}
if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(run(require("fs").readFileSync(process.argv[2],"utf8")),null,2));
