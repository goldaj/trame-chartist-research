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

const budgets=[0,1,2,4,8],K=8;
function local(y,w,init,kmax){let a=Array.from({length:2},()=>Array(kmax+1).fill(-Infinity));
 if(!y.length)return [0,...Array(kmax).fill(-Infinity)];
 for(let b=0;b<2;b++){let k=init===null?0:+(b!==init);if(k<=kmax)a[b][k]=+(b===y[0])*w[y[0]]}
 for(let i=1;i<y.length;i++){let b=Array.from({length:2},()=>Array(kmax+1).fill(-Infinity));for(let d=0;d<2;d++)for(let k=0;k<=kmax;k++)b[d][k]=Math.max(a[d][k],k?a[1-d][k-1]:-Infinity)+ +(d===y[i])*w[y[i]];a=b}
 return a[0].map((x,k)=>Math.max(x,a[1][k]))
}
function merge(a,b){return Array.from({length:a.length},(_,k)=>Math.max(...Array.from({length:k+1},(_,j)=>a[j]+b[k-j])))}
function cap(a,k){return Math.max(...a.slice(0,k+1))}
let checked=0;
for(let n=1;n<=6;n++)for(let word=0;word<2**n;word++){let y=Array.from({length:n},(_,i)=>(word>>i)&1),w=[.13,.27];for(let init of [null,0,1]){let exact=local(y,w,init,K),brute=Array(K+1).fill(-Infinity);for(let z=0;z<2**n;z++){let d=Array.from({length:n},(_,i)=>(z>>i)&1),k=+(init!==null&&init!==d[0])+sum(d.slice(1).map((b,j)=>+(b!==d[j]))),sc=sum(d.map((b,j)=>+(b===y[j])*w[y[j]]));brute[k]=Math.max(brute[k],sc)}A(exact.every((x,j)=>x===brute[j]||Math.abs(x-brute[j])<1e-12),"dp brute");checked++}}
for(let mask=0;mask<64;mask++){let y=Array.from({length:6},(_,i)=>(mask>>i)&1),w=[.13,.27],dp=merge(local(y.slice(0,3),w,0,K),local(y.slice(3),w,1,K)),brute=Array(K+1).fill(-Infinity);for(let z=0;z<64;z++){let d=Array.from({length:6},(_,i)=>(z>>i)&1),k=+(d[0]!==0)+ +(d[3]!==1)+sum([1,2,4,5].map(i=>+(d[i]!==d[i-1]))),sc=sum(d.map((b,i)=>+(b===y[i])*w[y[i]]));brute[k]=Math.max(brute[k],sc)}A(dp.every((x,k)=>x===brute[k]||Math.abs(x-brute[k])<1e-12),"merge brute");checked++}
let windows=[];
for(let lo=2015;lo<=2020;lo++){
 const hi=lo===2020?2022:lo+1,bound=Date.UTC(lo-1,0,1),start=Date.UTC(lo,0,1),end=Date.UTC(hi,0,1),tr=cases.filter(x=>x.d<bound),cal=cases.filter(x=>x.d>=bound&&x.d<start),te=cases.filter(x=>x.d>=start&&x.d<end);A(tr.at(-1).d<cal[0].d&&cal.at(-1).d<te[0].d,"split");
 let f=fit(tr,0),co=fit(tr,1),y=te.map(z=>z.y),n=[y.filter(x=>x===0).length,y.filter(x=>x===1).length],w=n.map(x=>1/(2*x)),last=te.map(z=>f[z.v[0]]),count=te.map(z=>co[z.v[1]]);
 const ba=(d,y)=>d.reduce((a,x,i)=>a+ +(x===y[i])/(2*n[y[i]]),0);
 function key(z,which){let b=f[z.v[0]];return which===0?b+":"+z.v[1]%9:b+":"+cmp3(z.v[1]%9,4)+":"+z.v[9]%3+":"+z.v[33]%3}
 function counts(xs,which){let m=new Map();for(let z of xs){let k=key(z,which),c=m.get(k)||[0,0];c[z.y]++;m.set(k,c)}A(sum([...m.values()].map(sum))===xs.length,"mass");return m}
 let variants=[];
 for(let which=0;which<2;which++){
 let tc=counts(tr,which),cc=counts(cal,which),cl=[cal.filter(z=>z.y===0).length,cal.filter(z=>z.y===1).length],keys=te.map(z=>key(z,which)),support=k=>Math.min(...(tc.get(k)||[0,0]),...(cc.get(k)||[0,0]))>=5;
 let cells=new Map();for(let i=0;i<keys.length;i++){let k=keys[i],a=cells.get(k)||[];a.push(i);cells.set(k,a)}
 const init=k=>{let b=Number(k[0]),c=cc.get(k);return c[1]*cl[0]>c[0]*cl[1]?1:c[1]*cl[0]<c[0]*cl[1]?0:b};
 let supported=sum([...cells].filter(([k])=>support(k)).map(([k,a])=>a.length)),supportedCells=[...cells.keys()].filter(support).length;

 let clRot=new Map();for(let j=0;j<cal.length;j++){let k=key(cal[j],which),v=clRot.get(k)||[0,0];v[cal[(j+7)%cal.length].y]++;clRot.set(k,v)}
 const tn=[tr.filter(z=>z.y===0).length,tr.filter(z=>z.y===1).length], weight=tn.map(x=>tr.length/(2*x));
 function route(len,threshold,delay,rotation,feedbackShift){
   let st=new Map();for(let [k] of cells)if(support(k)){let z=init(k);if(rotation){let c=clRot.get(k)||[0,0];z=c[1]*cl[0]>c[0]*cl[1]?1:c[1]*cl[0]<c[0]*cl[1]?0:Number(k[0])}st.set(k,{d:z,s:0,n:0})}
   let out=[],sw=0,events=0,swAt=[];
   for(let i=0;i<len;i++){let j=i-delay;if(j>=feedbackShift&&threshold!==Infinity){let v=st.get(keys[j]);if(v){let yy=y[j-feedbackShift];v.s=Math.max(0,v.s+(yy!==v.d?1:-1)*weight[yy]);v.n++;events++;if(v.n>=5&&v.s>=threshold&&sw<8){v.d=1-v.d;v.s=0;v.n=0;sw++;swAt.push(i)}}}out.push(st.get(keys[i])?.d??last[i])}
   A(sw<=8,"budget");return {out,sw,events,swAt}
 }
 let out=[];
 function lower(p,q){let rand=rng(0x7b34129),arr=[];for(let t=0;t<1000;t++){let n0=[0,0],d0=[0,0],m=0;while(m<y.length){let s=Math.floor(rand()*y.length);for(let z=0;z<14&&m<y.length;z++,m++){let i=(s+z)%y.length,v=y[i];n0[v]++;d0[v]+=+(p[i]===v)- +(q[i]===v)}}if(n0[0]&&n0[1])arr.push(.5*(d0[0]/n0[0]+d0[1]/n0[1]))}A(arr.length>900,"boot");return arr.sort((a,b)=>a-b)[Math.floor(.05*arr.length)]}
 let specs=[["FROZEN",Infinity,1,false,0],["CUSUM3",3,1,false,0],["CUSUM6",6,1,false,0],["LAG7-3",3,7,false,0],["LAG7-6",6,7,false,0],["CALROT3",3,1,true,0],["CALROT6",6,1,true,0],["SHIFT7-3",3,1,false,7],["SHIFT7-6",6,1,false,7]];
 let frozen=route(y.length,Infinity,1,false,0).out;
 for(let [name,t,d,r,s] of specs){let v=route(y.length,t,d,r,s),p=v.out;for(let k of [1,37,99,Math.floor(y.length/2),y.length-1]){A(JSON.stringify(route(k,t,d,r,s).out)===JSON.stringify(p.slice(0,k)),"causal prefix");checked++}
 let repairs=0,damages=0;for(let i=0;i<y.length;i++){if(p[i]!==last[i]){if(p[i]===y[i])repairs++;else damages++}}
 out.push({name,ba:ba(p,y),repairs,damages,switches:v.sw,events:v.events,lowerLast:lower(p,last),lowerCount:lower(p,count),lowerFrozen:lower(p,frozen)})}
 variants.push({name:which===0?"COUNT8":"COMPACT",supported,supportedCells,cells:cells.size,results:out});
 }windows.push({lo,hi,n:te.length,cls:n,last:ba(last,y),count:ba(count,y),variants})
}return {fixtures,featurePrefixes:prefix,switchFixtures:checked,budgets,windows}}
if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(run(require("fs").readFileSync(process.argv[2],"utf8")),null,2));
