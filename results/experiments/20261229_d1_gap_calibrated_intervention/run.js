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
function feat(rs,i){let r=rs[i],p=rs[i-1],sign=+(r.c>p.c),bits=Array.from({length:8},(_,j)=>+(rs[i-7+j].c>rs[i-8+j].c)),v=rs.slice(i-2,i+1).map(z=>[z.l,z.h]),shape=rs.slice(i-2,i+1).map(z=>[z.l-z.c,z.h-z.c]),old=rs.slice(i-5,i-2).map(z=>[z.l,z.h]),k=tri(...v);A(legal.has(k),"legal observed");let b=rs.slice(i-2,i+1).map(body),bc=rs.slice(i-2,i+1).map(z=>body(z).map(y=>y-z.c)),bo=rs.slice(i-5,i-2).map(body),t=tri(...b),m=0;A(legal.has(t),"body legal");for(let [j,[x,y]] of [[0,[0,1]],[1,[1,2]],[2,[0,2]]]){let pr=rel(v[x],v[y]),qr=rel(b[x],b[y]);A(pr===1||pr===qr,"containment");m+= +(pr!==qr)*2**j}let [g,z]=gb(rs,i),gl=gb(rs,i-1)[0],gr=gb(rs,i-7)[0],cnt=sum(Array.from({length:8},(_,j)=>+(gb(rs,i-j)[0]!==0))),ol=loc(r.o,p),cl=loc(r.c,p);return[sign,9*sign+sum(bits),3*sign+rel(v[1],v[2]),9*sign+3*rel(v[0],v[1])+rel(v[1],v[2]),27*sign+k,27*sign+tri(...shape),27*sign+tri(...old),27*sign+inv(k),27*sign+k,3*sign+rel(b[1],b[2]),9*sign+3*rel(b[0],b[1])+rel(b[1],b[2]),27*sign+t,27*sign+tri(...bc),27*sign+tri(...bo),27*sign+inv(t),27*sign+t,8*sign+m,3*sign+cmp3(g),3*sign+cmp3(z),9*sign+3*cmp3(g)+cmp3(z),9*sign+3*cmp3(g)+cmp3(Math.abs(g),Math.abs(z)),9*sign+3*cmp3(gl)+cmp3(z),9*sign+3*cmp3(gr)+cmp3(z),9*sign+cnt,2*sign+ +(g!==0),3*sign+ol,9*sign+3*ol+cl]}

let cases=[],prefix=0;for(let i=32;i<rows.length-1;i++){let v=feat(rows,i);A(v.every((x,j)=>Number.isInteger(x)&&x>=0&&x<sizes[j]),"code");if(i%31===0){A(JSON.stringify(feat(rows.slice(0,i+1),i))===JSON.stringify(v),"prefix");prefix++}cases.push({d:rows[i+1].d,y:+(rows[i+1].c>rows[i].c),v})}
function fit(tr,j){let size=sizes[j],n=[0,0],c=Array.from({length:2},()=>Array(size).fill(0));for(let z of tr){n[z.y]++;c[z.y][z.v[j]]++}A(c.every((a,y)=>sum(a)===n[y]),"mass");return c[0].map((x,k)=>{let a=(j===8||j===15)?(legal.has(k%27)?4/(2*legal.size):0):4/size;return +((c[1][k]+a)/(n[1]+4)>(x+a)/(n[0]+4))})}
const chosen=[17,19,20,21,22,25,26];
let windows=[];for(let lo=2015;lo<=2020;lo++){
 const hi=lo===2020?2022:lo+1,bound=Date.UTC(lo-1,0,1),start=Date.UTC(lo,0,1),end=Date.UTC(hi,0,1),
 tr=cases.filter(x=>x.d<bound),cal=cases.filter(x=>x.d>=bound&&x.d<start),te=cases.filter(x=>x.d>=start&&x.d<end);
 A(tr.at(-1).d<cal[0].d&&cal.at(-1).d<te[0].d,"split");
 let fitters=names.map((_,j)=>fit(tr,j)),tc=fitters.map((f,j)=>cal.map(z=>f[z.v[j]])),ta=fitters.map((f,j)=>te.map(z=>f[z.v[j]])),yc=cal.map(z=>z.y),yt=te.map(z=>z.y);
 function bootstrap(y,seed){let n=y.length,cls=[y.filter(x=>x===0).length,y.filter(x=>x===1).length],rd=rng(seed),ix=y.map((_,i)=>i),boots=Array.from({length:1000},()=>{let ii=[];while(ii.length<n){let k=Math.floor(rd()*n);for(let j=0;j<30&&ii.length<n;j++)ii.push((k+j)%n)}let ns=[0,0],a=new Float64Array(n);for(let i of ii){a[i]++;ns[y[i]]++}A(ns.every(x=>x>0),"nonexistent class");for(let i=0;i<n;i++)a[i]/=2*ns[y[i]];return a});
 let ba=d=>d.reduce((a,x,i)=>a+x/(2*cls[y[i]]),0);
 function cmp(a,b){let dd=a.map((v,i)=>+(v===y[i])- +(b[i]===y[i])),pos=ix.filter(i=>dd[i]===1),neg=ix.filter(i=>dd[i]===-1);let bt=boots.map(w=>{let s=0;for(let i of pos)s+=w[i];for(let i of neg)s-=w[i];return s}).sort((a,b)=>a-b);return{delta:ba(dd),lower:bt[50],repairs:pos.length,harms:neg.length,flips:pos.length+neg.length,byClass:[0,1].map(k=>({R:pos.filter(i=>y[i]===k).length,D:neg.filter(i=>y[i]===k).length}))}}
 return{cmp,score:d=>ba(d.map((v,i)=>+(v===y[i]))),cls}}
 let bc=bootstrap(yc,20261229+lo),bt=bootstrap(yt,20261229+lo),bp=bootstrap(yc.map((_,i)=>yc[(i+7)%yc.length]),20261229+lo);
 let result=ta.map((a,j)=>({name:names[j],ba:bt.score(a),vsLAST:bt.cmp(a,ta[0]),vsCOUNT:bt.cmp(a,ta[1])})),gates=[];
 for(let j of chosen){
  let baseC=tc[0],baseT=ta[0],rawC=tc[j],rawT=ta[j];
  for(let mode of ["GLOBAL","SIDE","SHIFT7"]){
    let sides=mode==="SIDE"?[0,1]:[-1],calstats=[],enabled=[];
    for(let side of sides){
      let a=rawC.map((v,i)=>side===-1||baseC[i]===side?v:baseC[i]),q=(mode==="SHIFT7"?bp:bc).cmp(a,baseC);
      let enough=q.flips>=30,ok=enough&&q.lower>0;calstats.push({side,...q,enough,ok});if(ok)enabled.push(side);
    }
    let a=rawT.map((v,i)=>enabled.includes(-1)||enabled.includes(baseT[i])?v:baseT[i]);
    A(a.every((v,i)=>v===baseT[i]||v===rawT[i]),"route");
    let vsLAST=bt.cmp(a,baseT);A(vsLAST.flips<=bt.cmp(rawT,baseT).flips,"subset");if(!enabled.length)A(vsLAST.flips===0,"closed");
    result.push({name:names[j]+"-"+mode,ba:bt.score(a),vsLAST,vsCOUNT:bt.cmp(a,ta[1]),vsPARENT:bt.cmp(a,rawT),calstats,enabled});
    gates.push({name:names[j]+"-"+mode,enabled,calstats});
  }
 }
 windows.push({lo,hi,n:yt.length,train:tr.length,cal:cal.length,cls:bt.cls,results:result,gates})
}return{fixtures,prefix,legal:[...legal].sort((a,b)=>a-b),windows}}
if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(run(require("fs").readFileSync(process.argv[2],"utf8")),null,2));
