function run(raw){
const A=(x,m)=>{if(!x)throw Error(m)};let h=0xcbf29ce484222325n;for(let i=0;i<raw.length;i++)h=((h^BigInt(raw.charCodeAt(i)))*0x100000001b3n)&0xffffffffffffffffn;A(h.toString(16)==="8bc16902c74ab2e0","hash");
const rows=raw.trimEnd().split("\n").slice(1).map(l=>{let a=l.split(",");return {d:Date.parse(a[0].replace(" ","T")),o:+a[1],h:+a[2],l:+a[3],c:+a[4],v:+a[5]}});A(rows.length===3653&&rows[0].d===Date.UTC(2012,0,1)&&rows.at(-1).d===Date.UTC(2021,11,31),"dates");A(rows.every((r,i)=>Number.isFinite(r.v)&&r.v>=0&&r.l>0&&r.l<=Math.min(r.o,r.c)&&Math.max(r.o,r.c)<=r.h&&(!i||r.d-rows[i-1].d===86400000)),"grid");

const sum=a=>a.reduce((x,y)=>x+y,0);function rng(seed){return()=>{seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return(seed>>>0)/4294967296}}

function med(a){let b=a.slice().sort((x,y)=>x-y);return (b[(b.length-1)>>1]+b[b.length>>1])/2}
const rr=rows.map((r,i)=>i?Math.log(r.c/rows[i-1].c):0),vol=rows.map(r=>r.v),rg=rows.map(r=>Math.log(r.h/r.l)),abs=rr.map(Math.abs),sign=rows.map((r,i)=>i?+(r.c>rows[i-1].c):0);
let cases=[];
for(let t=33;t<rows.length-1;t++){
 let a=+(abs[t]>med(abs.slice(t-32,t))),v=+(vol[t]>med(vol.slice(t-32,t))),g=+(rg[t]>med(rg.slice(t-32,t))),p=+(rows[t].c>(rows[t].h+rows[t].l)/2),word=sign.slice(t-7,t).reduce((s,z)=>2*s+z,0);
 let l=sign[t],y=sign[t+1],x=[...sign.slice(t-7,t),a,v,g,p];
 cases.push({d:rows[t+1].d,x,l,y,k:(2*word+l)*16+8*a+4*v+2*g+p})
}


function pop(x){let n=0;while(x){n+=x&1;x>>>=1}return n}
function diffuse(f,d,lambda,skip=-1){
let a=f.slice();for(let j=0;j<d;j++)if(j!==skip){let bit=1<<j;for(let i=0;i<a.length;i++)if(!(i&bit)){let x=a[i],y=a[i|bit];a[i]=x+lambda*y;a[i|bit]=y+lambda*x}}return a}
let fixtures=0;for(let d=1;d<=6;d++)for(let lam of [.25,.5])for(let skip of [-1,d-1]){let n=1<<d,f=Array.from({length:n},(_,i)=>(i*7+3)%11),a=diffuse(f,d,lam,skip);for(let i=0;i<n;i++){let b=sum(f.map((v,j)=>skip>=0&&((i^j)&(1<<skip))?0:v*lam**pop(i^j)));A(Math.abs(a[i]-b)<1e-10,"exact kernel");fixtures++}}

function exact(f,p,q,skip=-1){
let a=f.slice();for(let j=0;j<12;j++)if(j!==skip){let bit=1<<j;for(let i=0;i<a.length;i++)if(!(i&bit)){let x=a[i],y=a[i|bit];a[i]=q*x+p*y;a[i|bit]=q*y+p*x}}return a}
let out=[];
for(let lo of [2015,2016,2017,2018,2019,2020]){
let tr=cases.filter(x=>x.d<Date.UTC(lo,0,1)),lf=[0,1].map(y=>{let f=[2n,2n];for(let z of tr)if(z.y===y)f[z.l]++;return f}),n=lf.map(a=>a.reduce((x,y)=>x+y,0n)),ld=[0,1].map(i=>lf[1][i]*n[0]>lf[0][i]*n[1]);
let seen=new Set(tr.map(z=>z.k)),fs=[0,1].map(y=>{let f=Array(4096).fill(1n);for(let z of tr)if(z.y===y)f[z.k]+=1024n;return f});let modes=[];
for(let [name,p,q,skip] of [["LOOKUP",0n,1n,-1],["DIFF25",1n,4n,-1],["DIFF50",1n,2n,-1],["LOCK25",1n,4n,4],["LOCK50",1n,2n,4]]){
let f=fs.map(v=>exact(v,p,q,skip)),nn=f.map(v=>v.reduce((a,b)=>a+b,0n)),flips=[],margins=[],ties=0,fd=fs.map(v=>diffuse(v.map(Number),12,Number(p)/Number(q),skip)),norms=fd.map(sum);
for(let i=0;i<4096;i++){let pos=f[1][i]*nn[0],neg=f[0][i]*nn[1],delta=pos-neg,pb=Number(pos)/Number(pos+neg),p2=(fd[1][i]/norms[1])/((fd[1][i]/norms[1])+(fd[0][i]/norms[0]));A(Math.abs(pb-p2)<1e-12,"float parity");let ref=ld[(i>>4)&1];flips.push((delta>0n)!==ref);margins.push(Number(delta)/Number(pos+neg)*(ref?1:-1));ties+=+(delta===0n)}
modes.push({name,nominal_flips:flips.filter(Boolean).length,seen_flips:[...seen].filter(i=>flips[i]).length,unseen_flips:flips.filter((v,i)=>v&&!seen.has(i)).length,train_cases_flipped:tr.filter(z=>flips[z.k]).length,minimum_aligned_margin:Math.min(...margins),ties});
}out.push({train_end:lo-1,train:tr.length,seen:seen.size,modes})}
return {fixtures,windows:out}}
if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(run(require("fs").readFileSync(process.argv[2],"utf8")),null,2));