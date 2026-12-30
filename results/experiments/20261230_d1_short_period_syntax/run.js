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
const baseFeat=feat;
names.push("MEAN-MAG","MED-MAG","MEAN-COUNT","MEAN-ROT","MEAN-LAG7","SUM-MAG","MAG-COUNT");sizes.push(8,8,24,8,8,6,6);
function stats(s,a){let x=[[],[]];s.forEach((v,j)=>x[v].push(a[j]));if(x.some(v=>!v.length))return [3,3];let mean=v=>sum(v)/v.length;let median=v=>{v=v.slice().sort((a,b)=>a-b);let i=Math.floor(v.length/2);return v.length%2?v[i]:(v[i-1]+v[i])/2};return[cmp3(mean(x[1]),mean(x[0])),cmp3(median(x[1]),median(x[0]))]}
for(let mask=0;mask<256;mask++){let s=Array.from({length:8},(_,j)=>(mask>>j)&1),a=[1,3,7,9,15,21,35,63],x=stats(s,a);A(JSON.stringify(x)===JSON.stringify(stats(s,a.map(v=>v*2))),"scale inv");A(JSON.stringify(x)===JSON.stringify(stats(s.slice().reverse(),a.slice().reverse())),"joint permutation");if(mask===0||mask===255)A(x[0]===3&&x[1]===3,"empty class");fixtures++}
A(stats([0,0,0,1],[2,2,2,2])[0]===1,"mean ignores counts");fixtures++;
feat=function(rs,i){let b=baseFeat(rs,i),r=Array.from({length:8},(_,j)=>{let k=i-7+j;return(rs[k].c-rs[k-1].c)/rs[k-1].c}),s=r.map(x=>+(x>0)),a=r.map(Math.abs),last=b[0],x=stats(s,a),c=cmp3(sum(s),4),rot=stats(s,a.slice(1).concat(a[0]))[0],lag=stats(s,Array.from({length:8},(_,j)=>{let k=i-14+j;return Math.abs((rs[k].c-rs[k-1].c)/rs[k-1].c)}))[0];return b.concat([4*last+x[0],4*last+x[1],12*last+3*x[0]+c,4*last+rot,4*last+lag,3*last+cmp3(sum(r)),3*last+c])};
const magFeat=feat;
names.push("RUN","TRANS","RUN-COUNT","RUN-TRANS","RUN-ROT","RUN-LAG7","TRANS-LAG7","RUN-CAP3");
sizes.push(16,16,144,128,16,16,16,6);
function rt(s){let l=1,t=0;for(let j=7;j>0&&s[j]===s[j-1];j--)l++;for(let j=1;j<8;j++)t+=+(s[j]!==s[j-1]);return[l,t]}
for(let mask=0;mask<256;mask++){let s=Array.from({length:8},(_,j)=>(mask>>j)&1),[l,t]=rt(s);A(l>=1&&l<=8&&t>=0&&t<=7&&(l===8)===(t===0),"run bounds");A(JSON.stringify([l,t])===JSON.stringify(rt(s.map(v=>1-v))),"complement");A(t===rt(s.slice().reverse())[1],"reverse trans");A(sum(s)===sum(s.slice(1).concat(s[0])),"rot count");fixtures++}
feat=function(rs,i){let b=magFeat(rs,i),last=b[0],s=Array.from({length:8},(_,j)=>+(rs[i-7+j].c>rs[i-8+j].c)),lag=Array.from({length:8},(_,j)=>+(rs[i-14+j].c>rs[i-15+j].c)),[l,t]=rt(s),[ll,lt]=rt(lag),lr=rt(s.slice(1).concat(s[0]))[0],h=sum(s);return b.concat([8*last+l-1,8*last+t,72*last+9*(l-1)+h,64*last+8*(l-1)+t,8*last+lr-1,8*last+ll-1,8*last+lt,3*last+Math.min(l,3)-1])};
const runFeat=feat,runLegal=Array.from({length:8},()=>new Set());
function rcode(s,lag){let last=s[7],h=sum(s),[l,t]=rt(s),[ll,lt]=rt(lag),lr=rt(s.slice(1).concat(s[0]))[0];return[8*last+l-1,8*last+t,72*last+9*(l-1)+h,64*last+8*(l-1)+t,8*last+lr-1,8*last+ll-1,8*last+lt,3*last+Math.min(l,3)-1]}
for(let mask=0;mask<32768;mask++){let w=Array.from({length:15},(_,j)=>(mask>>j)&1),s=w.slice(7),lag=w.slice(0,8),c=rcode(s,lag);c.forEach((v,j)=>{A(v>=0&&v<sizes[44+j],"code bound");runLegal[j].add(v)});fixtures++}
for(let j=0;j<8;j++){let size=sizes[44+j],k=0;for(let v of runLegal[j])k+=+(v<size/2);A(k*2===runLegal[j].size,"complement cardinality");names.push(names[44+j]+"-LEGAL");sizes.push(size)}
feat=function(rs,i){let b=runFeat(rs,i),c=b.slice(44,52);A(c.every((v,j)=>runLegal[j].has(v)),"actual legal");return b.concat(c)};

const envParent=feat;
names.push("ENV-POS","ENV-CLOSE-POS","ENV-LAG-POS","ENV-PATH","ENV-CLOSE-PATH","ENV-LAG-PATH","ENV-EXT","ENV-CLOSE-EXT","ENV-LAG-EXT");
sizes.push(10,10,10,50,50,50,8,8,8);
function zone(x,l,h){if(x<l)return 0;if(x>h)return 4;if(l===h)return 2;const p=3*(x-l),w=h-l;return p<w?1:p<2*w?2:3}
function band(rs,i,lag,closes){const a=rs.slice(i-8-lag,i-lag);A(a.length===8,"band length");return [Math.min(...a.map(r=>closes?r.c:r.l)),Math.max(...a.map(r=>closes?r.c:r.h))]}
function env(r,B){const[l,h]=B,o=zone(r.o,l,h),c=zone(r.c,l,h),m=+(r.h>h)+2*(r.l<l);return[c,5*o+c,m]}
let envFixtures=0;
for(let l=0;l<=5;l++)for(let h=l;h<=5;h++)for(let a=-1;a<=6;a++)for(let b=a;b<=6;b++)for(let o=a;o<=b;o++)for(let c=a;c<=b;c++){
 const r={l:a,h:b,o,c},x=env(r,[l,h]),scale=v=>3*v+17;
 const y=env({l:scale(a),h:scale(b),o:scale(o),c:scale(c)},[scale(l),scale(h)]);
 A(JSON.stringify(x)===JSON.stringify(y),"envelope positive affine");A(x[0]>=0&&x[0]<=4&&x[1]>=0&&x[1]<25&&x[2]>=0&&x[2]<4,"zone bound");
 A(x[0]<4||Boolean(x[2]&1),"close above implies extension");A(x[0]>0||Boolean(x[2]&2),"close below implies extension");
 if(l===h&&c===l)A(x[0]===2,"flat zone");if(o===c)A(x[1]===6*x[0],"no body path");envFixtures++;
}
feat=function(rs,i){const b=envParent(rs,i),r=rs[i],last=b[0],B=band(rs,i,0,false),C=band(rs,i,0,true),L=band(rs,i,8,false);
 A(B[0]<=C[0]&&B[1]>=C[1],"close band contained");
 const a=env(r,B),c=env(r,C),l=env(r,L);return b.concat([5*last+a[0],5*last+c[0],5*last+l[0],25*last+a[1],25*last+c[1],25*last+l[1],4*last+a[2],4*last+c[2],4*last+l[2]])};

const rvParent=feat;
names.push("RV-RANGE","RV-VOL","RV-DIFF","RV-JOINT","RV-DIFF-LAG7","RV-JOINT-LAG7");sizes.push(6,6,10,18,10,18);
function tercile(r){A(Number.isInteger(r)&&r>=0&&r<=16,"rank bound");return Math.min(2,Math.floor(3*r/16))}
function ordRank(xs,x,cmp){let n=0;for(let z of xs){let j=cmp(z,x);n+=j<0?2:j===0?1:0}return tercile(n)}
function relRange(a,b){const x=(a.h-a.l)*b.o,y=(b.h-b.l)*a.o;A(Number.isSafeInteger(x)&&Number.isSafeInteger(y),"range cross product");return x<y?-1:x>y?1:0}
function vol(a,b){return a.v<b.v?-1:a.v>b.v?1:0}
function ranks(rs,i){let curr=rs[i],prior=rs.slice(i-8,i);A(prior.length===8,"rank length");return [ordRank(prior,curr,relRange),ordRank(prior,curr,vol)]}
function rvc(last,r,v,l){return [3*last+r,3*last+v,5*last+r-v+2,9*last+3*r+v,5*last+r-l+2,9*last+3*r+l]}
let rvFixtures=0;
for(let a=0;a<3**9;a++){let n=a,x=[];for(let j=0;j<9;j++){let v=n%3;n=Math.floor(n/3);x.push({o:10,h:10+v,l:10,v})}let r=ranks(x,8);A(r[0]===r[1],"matched ranks");A(JSON.stringify(r)===JSON.stringify(ranks(x.map(z=>({o:z.o*7,h:z.h*7,l:z.l*7,v:z.v*11})),8)),"positive scaling");rvFixtures++}
for(let last=0;last<=1;last++)for(let r=0;r<3;r++)for(let v=0;v<3;v++)for(let l=0;l<3;l++){let a=rvc(last,r,v,l);A(a.every((x,j)=>x>=0&&x<sizes[69+j]),"codes");A(a[2]%5===r-v+2&&a[3]%9===3*r+v,"decodable");if(v===l)A(a[2]===a[4]&&a[3]===a[5],"lag identity");rvFixtures++}
feat=function(rs,i){let b=rvParent(rs,i),[r,v]=ranks(rs,i),l=ranks(rs,i-7)[1];return b.concat(rvc(b[0],r,v,l))};

const periodParent=feat;
names.push("PER-2","PER-3","PER-CMP","PER-JOINT","PER-CMP-ROT","PER-CMP-LAG7","PER-PHASE","PER-PHASE-ROT","PER-PHASE-LAG7");
sizes.push(6,6,6,18,6,6,10,10,10);
function period(s){
 let m2=0,m3=0;for(let j=2;j<8;j++)m2+=+(s[j]!==s[j-2]);for(let j=3;j<8;j++)m3+=+(s[j]!==s[j-3]);
 let a=cmp3(2*m2,6),b=cmp3(2*m3,5),c=cmp3(5*m2,6*m3);
 // Phase state: two historical votes agree 0 or 1, or differ; distinct tie when equal mismatch rates.
 let v2=s[6],v3=s[5],phase=c===1?4:(c===0?v2:v3)+(v2!==v3?2:0);if(phase>4)throw Error("phase");
 return [a,b,c,phase,m2,m3];
}
let periodFixtures=0,periodRotDiff=0;
for(let mask=0;mask<256;mask++){
 const s=Array.from({length:8},(_,j)=>(mask>>j)&1),a=period(s),b=period(s.slice().reverse()),c=period(s.map(x=>1-x)),r=period(s.slice(1).concat(s[0]));
 A(a[0]===b[0]&&a[1]===b[1]&&a[2]===b[2]&&a[4]===b[4]&&a[5]===b[5],"reverse mismatch");A(a[0]===c[0]&&a[1]===c[1]&&a[2]===c[2],"complement mismatch");
 A(a[3]>=0&&a[3]<5,"phase range");A((a[4]===0)===s.slice(2).every((x,j)=>x===s[j]),"exact repeat2");A((a[5]===0)===s.slice(3).every((x,j)=>x===s[j]),"exact repeat3");
 periodRotDiff+=+(a[2]!==r[2]);periodFixtures++;
}A(periodRotDiff>0,"order witness");
feat=function(rs,i){let b=periodParent(rs,i),last=b[0],s=Array.from({length:8},(_,j)=>+(rs[i-7+j].c>rs[i-8+j].c)),lag=Array.from({length:8},(_,j)=>+(rs[i-14+j].c>rs[i-15+j].c)),a=period(s),r=period(s.slice(1).concat(s[0])),l=period(lag);
return b.concat([3*last+a[0],3*last+a[1],3*last+a[2],9*last+3*a[0]+a[1],3*last+r[2],3*last+l[2],5*last+a[3],5*last+r[3],5*last+l[3]])};

let cases=[],prefix=0;for(let i=32;i<rows.length-1;i++){let v=feat(rows,i);A(v.every((x,j)=>Number.isInteger(x)&&x>=0&&x<sizes[j]),"code");if(i%31===0){A(JSON.stringify(feat(rows.slice(0,i+1),i))===JSON.stringify(v),"prefix");prefix++}cases.push({d:rows[i+1].d,y:+(rows[i+1].c>rows[i].c),v})}
function fit(tr,j){let size=sizes[j],n=[0,0],c=Array.from({length:2},()=>Array(size).fill(0));for(let z of tr){n[z.y]++;c[z.y][z.v[j]]++}A(c.every((a,y)=>sum(a)===n[y]),"mass");return c[0].map((x,k)=>{let a=j>=52&&j<60?(runLegal[j-52].has(k)?4/runLegal[j-52].size:0):(j===8||j===15)?(legal.has(k%27)?4/(2*legal.size):0):4/size;return +((c[1][k]+a)/(n[1]+4)>(x+a)/(n[0]+4))})}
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
 
 for(let j=37;j<44;j++){let v=result[j];v.vsROT=bt.cmp(ta[j],ta[40]);v.vsLAG7=bt.cmp(ta[j],ta[41]);v.vsMAGCOUNT=bt.cmp(ta[j],ta[43]);}
 for(let j=44;j<52;j++){let v=result[j];v.vsROT=bt.cmp(ta[j],ta[48]);v.vsLAG7=bt.cmp(ta[j],ta[49]);v.vsTRANS=bt.cmp(ta[j],ta[45]);}
 for(let j=52;j<60;j++){let v=result[j];v.vsPARENT=bt.cmp(ta[j],ta[j-8]);v.vsROT=bt.cmp(ta[j],ta[56]);v.vsLAG7=bt.cmp(ta[j],ta[57]);}
 for(let j=60;j<69;j++){let g=60+3*Math.floor((j-60)/3),v=result[j];v.vsCLOSE=bt.cmp(ta[j],ta[g+1]);v.vsLAG=bt.cmp(ta[j],ta[g+2]);v.codeDiffClose=te.filter(x=>x.v[j]!==x.v[g+1]).length;v.codeDiffLag=te.filter(x=>x.v[j]!==x.v[g+2]).length;v.alias=names.filter((_,k)=>k<j&&ta[k].every((x,i)=>x===ta[j][i]));}
 for(let j=69;j<75;j++){let v=result[j];v.vsRange=bt.cmp(ta[j],ta[69]);v.vsVolume=bt.cmp(ta[j],ta[70]);v.vsLag=bt.cmp(ta[j],ta[j===71?73:74]);v.codeDiffLag=j===71||j===72?te.filter(x=>x.v[j]!==x.v[j+2]).length:null;v.alias=names.filter((_,k)=>k<j&&ta[k].every((x,i)=>x===ta[j][i]));}
 for(let j=75;j<84;j++){let v=result[j];v.vsROT=bt.cmp(ta[j],ta[j<81?79:82]);v.vsLAG7=bt.cmp(ta[j],ta[j<81?80:83]);v.vsTRANS=bt.cmp(ta[j],ta[45]);v.alias=names.filter((_,k)=>k<j&&ta[k].every((x,i)=>x===ta[j][i]));v.codeDiffRot=j===77||j===81?te.filter(x=>x.v[j]!==x.v[j===77?79:82]).length:null;v.codeDiffLag=j===77||j===81?te.filter(x=>x.v[j]!==x.v[j===77?80:83]).length:null;}
windows.push({lo,hi,n:yt.length,train:tr.length,cal:cal.length,cls:bt.cls,results:result,diag:{meanRot:te.filter(x=>x.v[37]!==x.v[40]).length,meanLag:te.filter(x=>x.v[37]!==x.v[41]).length,meanMed:te.filter(x=>x.v[37]!==x.v[38]).length,absent:te.filter(x=>x.v[37]%4===3).length,distinct:new Set(ta.slice(37,44).map(v=>v.join(""))).size,runRot:te.filter(x=>x.v[44]!==x.v[48]).length,runLag:te.filter(x=>x.v[44]!==x.v[49]).length,runDistinct:new Set(ta.slice(44,52).map(v=>v.join(""))).size,legalDistinct:new Set(ta.slice(52).map(v=>v.join(""))).size}})
}return{fixtures,envFixtures,rvFixtures,periodFixtures,periodRotDiff,prefix,runLegal:runLegal.map((g,j)=>({name:names[44+j],legal:g.size,product:sizes[44+j]})),legal:[...legal].sort((a,b)=>a-b),windows}}
if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(run(require("fs").readFileSync(process.argv[2],"utf8")),null,2));
