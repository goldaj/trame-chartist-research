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

let windows=[],checks=0;
function prior(post,t,end,L,base){let from=Math.max(0,end-L);return end===from?base:sum(post.slice(from,end))/(end-from)}
for(let mask=0;mask<128;mask++){let a=Array.from({length:7},(_,i)=>(mask>>i)&1);for(let i=1;i<=7;i++){A(prior(a,0,i,3,.5)===sum(a.slice(Math.max(0,i-3),i))/Math.min(i,3),"window prior");checks++}}
for(let lo=2015;lo<=2020;lo++){
 const hi=lo===2020?2022:lo+1,bound=Date.UTC(lo-1,0,1),start=Date.UTC(lo,0,1),end=Date.UTC(hi,0,1),tr=cases.filter(x=>x.d<bound),cal=cases.filter(x=>x.d>=bound&&x.d<start),te=cases.filter(x=>x.d>=start&&x.d<end);A(tr.at(-1).d<cal[0].d&&cal.at(-1).d<te[0].d,"split");
 let f=fit(tr,0),co=fit(tr,1),y=te.map(z=>z.y),n=[y.filter(x=>x===0).length,y.filter(x=>x===1).length],last=te.map(z=>f[z.v[0]]),count=te.map(z=>co[z.v[1]]),tn=[tr.filter(z=>z.y===0).length,tr.filter(z=>z.y===1).length],trainPrior=tn[1]/tr.length;
 const ba=(d,y)=>d.reduce((a,x,i)=>a+ +(x===y[i])/(2*n[y[i]]),0);
 function key(z,which){let b=f[z.v[0]];return which===0?b+":"+z.v[1]%9:b+":"+cmp3(z.v[1]%9,4)+":"+z.v[9]%3+":"+z.v[33]%3}
 function lower(p,q){let rand=rng(0x7b34129),arr=[];for(let t=0;t<1000;t++){let n0=[0,0],d0=[0,0],m=0;while(m<y.length){let s=Math.floor(rand()*y.length);for(let z=0;z<14&&m<y.length;z++,m++){let i=(s+z)%y.length,v=y[i];n0[v]++;d0[v]+=+(p[i]===v)- +(q[i]===v)}}if(n0[0]&&n0[1])arr.push(.5*(d0[0]/n0[0]+d0[1]/n0[1]))}A(arr.length>900,"boot");return arr.sort((a,b)=>a-b)[Math.floor(.05*arr.length)]}
 let variants=[];
 for(let which=0;which<2;which++){
 let counts=(xs)=>{let m=new Map();for(let z of xs){let k=key(z,which),a=m.get(k)||[0,0];a[z.y]++;m.set(k,a)}return m};
 let t=counts(tr),c=counts(cal),support=k=>Math.min(...(t.get(k)||[0,0]),...(c.get(k)||[0,0]))>=5;
 // P(y=1 | x) smoothed toward TRAIN prior, fixed; exactly same sign versus TRAIN prior as unweighted table.
 let post=k=>{let a=t.get(k)||[0,0];return support(k)?(a[1]+4*trainPrior)/(sum(a)+4):trainPrior};
 let pk=cal.concat(te).map(z=>post(key(z,which))),keys=te.map(z=>key(z,which)),supported=keys.filter(support).length;
 let eps=1e-12,bpred=keys.map((k,i)=>!support(k)||Math.abs(post(k)-trainPrior)<eps?last[i]:+(post(k)>trainPrior));
 function route(n,L,lag,mode){let p=[],th=[];for(let i=0;i<n;i++){let end=cal.length+(mode==="FROZEN"?0:Math.max(0,i-lag+1));A(end<=cal.length+i,"prior cutoff");let pp=mode==="STATIC"?trainPrior:prior(pk,0,end,L,trainPrior),k=keys[i],q=post(k);p.push(!support(k)||Math.abs(q-pp)<eps?bpred[i]:+(q>pp));th.push(pp)}return {p,th}}
 let variants2=[["STATIC",90,1,"STATIC"],["CAL90",90,1,"FROZEN"],["ONLINE90",90,1,"ONLINE"],["ONLINE180",180,1,"ONLINE"],["LAG7-90",90,7,"ONLINE"]],out=[];
 for(let [name,L,lag,mode] of variants2){let z=route(y.length,L,lag,mode),p=z.p;for(let k of [1,37,99,Math.floor(y.length/2),y.length-1]){let w=route(k,L,lag,mode);A(JSON.stringify(w.p)===JSON.stringify(p.slice(0,k))&&JSON.stringify(w.th)===JSON.stringify(z.th.slice(0,k)),"prior prefix");checks++}
 let repairs=0,damages=0;for(let i=0;i<y.length;i++)if(p[i]!==last[i]){if(p[i]===y[i])repairs++;else damages++}
 out.push({name,ba:ba(p,y),repairs,damages,changedBase:p.filter((v,i)=>v!==bpred[i]).length,lowerLast:lower(p,last),lowerCount:lower(p,count),lowerBase:lower(p,bpred),meanPrior:sum(z.th)/z.th.length,minPrior:Math.min(...z.th),maxPrior:Math.max(...z.th)})}
 variants.push({name:which===0?"COUNT8":"COMPACT",supported,trainPrior,actualTestPrevalence:n[1]/sum(n),results:out})
 }
 windows.push({lo,hi,n:te.length,cls:n,last:ba(last,y),count:ba(count,y),variants})
}return {fixtures,featurePrefixes:prefix,priorChecks:checks,windows}}
if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(run(require("fs").readFileSync(process.argv[2],"utf8")),null,2));
