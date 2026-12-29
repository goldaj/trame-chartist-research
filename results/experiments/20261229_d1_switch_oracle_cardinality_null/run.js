function run(raw){
const A=(x,m)=>{if(!x)throw Error(m)};let h=0xcbf29ce484222325n;for(let i=0;i<raw.length;i++)h=((h^BigInt(raw.charCodeAt(i)))*0x100000001b3n)&0xffffffffffffffffn;A(h.toString(16)==="8bc16902c74ab2e0","hash");
function cents(s){A(/^\d+(?:\.\d{1,2})?$/.test(s),"decimal");let [a,b=""]=s.split(".");return 100*Number(a)+Number((b+"00").slice(0,2))}
const rows=raw.trimEnd().split("\n").slice(1).map(l=>{let a=l.split(",");return {d:Date.parse(a[0].replace(" ","T")),o:cents(a[1]),h:cents(a[2]),l:cents(a[3]),c:cents(a[4]),v:Math.round(Number(a[5])*1e8)}});A(rows.length===3653&&rows[0].d===Date.UTC(2012,0,1)&&rows.at(-1).d===Date.UTC(2021,11,31),"dates");A(rows.every((r,i)=>Number.isSafeInteger(r.v)&&r.v>=0&&r.l>0&&r.l<=Math.min(r.o,r.c)&&Math.max(r.o,r.c)<=r.h&&(!i||r.d-rows[i-1].d===86400000)),"grid");

const sum=a=>a.reduce((x,y)=>x+y,0);function rng(seed){return()=>{seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return(seed>>>0)/4294967296}}

















const names=["LAST","COUNT","RANGE","VOLUME","LOC","RV","RLOC","COMB","ROT"],sizes=[2,18,3,3,3,9,9,3,3,3,9,9];
function rank(v,a){return(a.filter(x=>x<v).length+.5*a.filter(x=>x===v).length)/a.length}
function band(p){return Math.min(2,Math.floor(3*p))}
function f(i,rs){let sign=j=>+(rs[j].c>rs[j-1].c),a=Array.from({length:8},(_,k)=>sign(i-7+k)),ohlcv=j=>{let range=r=>(r.h-r.l)/r.c,r=rs[j],hist=rs.slice(j-16,j),x=band(rank(range(r),hist.map(range))),v=band(rank(r.v,hist.map(t=>t.v))),l=band(r.h===r.l?.5:(r.c-r.l)/(r.h-r.l));return[x,v,l,3*x+v,3*x+l]};return[a[7],9*a[7]+sum(a),...ohlcv(i),...ohlcv(i-7)]}
let fixtures=0;for(let u of [0,.3333333333333333,.5,.6666666666666666,1]){A(band(u)>=0&&band(u)<=2,"band");fixtures++}A(rank(1,[1,1,1])===.5,"tie");A(rank(0,[1,1])===0&&rank(2,[1,1])===1,"rank");fixtures+=3;let z=Array.from({length:33},()=>({c:100,h:100,l:100,v:1}));A(JSON.stringify(f(32,z))===JSON.stringify([0,0,1,1,1,4,4,1,1,1,4,4]),"flat");fixtures++;
let cases=[],prefix=0;for(let i=32;i<rows.length-1;i++){let k=f(i,rows);if(i%31===0){A(JSON.stringify(k)===JSON.stringify(f(i,rows.slice(0,i+1))),"prefix");prefix++}cases.push({d:rows[i+1].d,y:+(rows[i+1].c>rows[i].c),k})}
function fit(tr){return sizes.map((sz,j)=>{let a=Array.from({length:2},()=>Array(sz).fill(0)),n=[0,0];for(let z of tr){a[z.y][z.k[j]]++;n[z.y]++}return Array.from({length:sz},(_,k)=>{let u=(a[0][k]+4/sz)/(n[0]+4),v=(a[1][k]+4/sz)/(n[1]+4);return v/(u+v)})})}

const budgets=[0,1,2,4,8,16,32,64];
function curve(D,y,K){
 let m=D.length,n=y.length,n1=sum(y),n0=n-n1;A(n0>0&&n1>0,"classes");let w=y.map(v=>v?n0:n1),M=m*(K+1),prev=new Float64Array(M),next=new Float64Array(M);
 for(let k=0;k<=K;k++)for(let j=0;j<m;j++)prev[k*m+j]=D[j][0]===y[0]?w[0]:0;
 for(let i=1;i<n;i++){
  let b=-1,b2=-1,who=-1;
  for(let k=0;k<=K;k++){
   let nb=-1,nb2=-1,nwho=-1;
   for(let j=0;j<m;j++){let v=prev[k*m+j];if(v>nb){nb2=nb;nb=v;nwho=j}else if(v>nb2)nb2=v;
    let alt=k?j===who?b2:b:-1;next[k*m+j]=Math.max(v,alt)+(D[j][i]===y[i]?w[i]:0)
   }b=nb;b2=nb2;who=nwho;
  }[prev,next]=[next,prev]
 }
 let out=[];for(let k=0;k<=K;k++)out.push(Math.max(...prev.slice(k*m,(k+1)*m))/(2*n0*n1));return out
}
function brute(D,y,K){let n=y.length,n1=sum(y),n0=n-n1,best=0;function rec(i,last,c,score){if(i===n){best=Math.max(best,score);return}for(let j=0;j<D.length;j++){let k=c+ +(i>0&&last!==j);if(k<=K)rec(i+1,j,k,score+(D[j][i]===y[i]?(y[i]?n0:n1):0))}}rec(0,-1,0,0);return best/(2*n0*n1)}
let fixtureRng=rng(8811);for(let z=0;z<80;z++){let y=[0,1,+(fixtureRng()>.5),+(fixtureRng()>.5)],D=Array.from({length:3},()=>y.map(()=>+(fixtureRng()>.5))),c=curve(D,y,3);for(let k=0;k<=3;k++){A(c[k]===brute(D,y,k),"DP fixture");fixtures++}}
let windows=[];for(let lo of [2019,2020]){let hi=lo===2020?2022:lo+1,start=Date.UTC(lo,0,1),end=Date.UTC(hi,0,1),tr=cases.filter(x=>x.d<start),te=cases.filter(x=>x.d>=start&&x.d<end),fit0=fit(tr);A(tr.at(-1).d<te[0].d,"split");let D=Array.from({length:7},(_,j)=>te.map(z=>+(fit0[j][z.k[j]]>.5))),y=te.map(z=>z.y),n=y.length,actual=curve(D,y,64);A(actual.every((x,j)=>!j||x>=actual[j-1]),"monotone");let n1=sum(y),n0=n-n1,score=v=>sum(v.map((x,i)=>x===y[i]?(y[i]?n0:n1):0))/(2*n0*n1),free=score(y.map((v,i)=>D.some(d=>d[i]===v)?v:1-v)),base=score(D[0]);let rd=rng(20261229+lo),rot=(a,k)=>a.map((_,i)=>a[(i+k)%n]),nulls=[[],[]];for(let z=0;z<60;z++){let k=1+Math.floor(rd()*(n-1));nulls[0].push(curve(D.map((v,j)=>j?rot(v,k):v),y,64));nulls[1].push(curve(D.map((v,j)=>j?rot(v,1+Math.floor(rd()*(n-1))):v),y,64))}
function summary(z,k){let a=z.map(c=>c[k]).sort((a,b)=>a-b);return{mean:sum(a)/a.length,q05:a[Math.floor(.05*a.length)],q95:a[Math.floor(.95*a.length)],atLeastActual:a.filter(v=>v>=actual[k]).length}}
windows.push({lo,hi,n,train:tr.length,base,free,results:budgets.map(k=>({k,actual:actual[k],synchronous:summary(nulls[0],k),independent:summary(nulls[1],k)}))})}
return{origins:cases.length,fixtures,prefix,windows}}
if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(run(require("fs").readFileSync(process.argv[2],"utf8")),null,2));