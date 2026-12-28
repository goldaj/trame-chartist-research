function run(raw){
const A=(x,m)=>{if(!x)throw Error(m)};let h=0xcbf29ce484222325n;for(let i=0;i<raw.length;i++)h=((h^BigInt(raw.charCodeAt(i)))*0x100000001b3n)&0xffffffffffffffffn;A(h.toString(16)==="8bc16902c74ab2e0","hash");
const rows=raw.trimEnd().split("\n").slice(1).map(l=>{let a=l.split(",");return {d:Date.parse(a[0].replace(" ","T")),o:+a[1],h:+a[2],l:+a[3],c:+a[4],v:+a[5]}});A(rows.length===3653&&rows[0].d===Date.UTC(2012,0,1)&&rows.at(-1).d===Date.UTC(2021,11,31),"dates");A(rows.every((r,i)=>Number.isFinite(r.v)&&r.v>=0&&r.l>0&&r.l<=Math.min(r.o,r.c)&&Math.max(r.o,r.c)<=r.h&&(!i||r.d-rows[i-1].d===86400000)),"grid");

const sum=a=>a.reduce((x,y)=>x+y,0);function rng(seed){return()=>{seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return(seed>>>0)/4294967296}}

function med(a){let b=a.slice().sort((x,y)=>x-y);return (b[(b.length-1)>>1]+b[b.length>>1])/2}
const rr=rows.map((r,i)=>i?Math.log(r.c/rows[i-1].c):0),vol=rows.map(r=>r.v),rg=rows.map(r=>Math.log(r.h/r.l)),abs=rr.map(Math.abs),sign=rows.map((r,i)=>i?+(r.c>rows[i-1].c):0);
let cases=[];
for(let t=33;t<rows.length-1&&rows[t+1].d<Date.UTC(2020,0,1);t++){
 let a=+(abs[t]>med(abs.slice(t-32,t))),v=+(vol[t]>med(vol.slice(t-32,t))),g=+(rg[t]>med(rg.slice(t-32,t))),p=+(rows[t].c>(rows[t].h+rows[t].l)/2),word=sign.slice(t-7,t).reduce((s,z)=>2*s+z,0);
 let l=sign[t],y=sign[t+1],x=[...sign.slice(t-7,t),a,v,g,p];
 cases.push({d:rows[t+1].d,x,l,y,k:(2*word+l)*16+8*a+4*v+2*g+p})
}

function gcd(a,b){while(b){let r=a%b;a=b;b=r}return a<0n?-a:a}
function F(n,d=1n){A(d>0n,"den");let g=gcd(n,d);return [n/g,d/g]}
function add(a,b){return F(a[0]*b[1]+b[0]*a[1],a[1]*b[1])}
function val(a){return Number(a[0]*1000000000000000n/a[1])/1e15}
const Ccache=new Map,cache=new Map;
function C(n,k){if(k<0||k>n)return 0n;k=Math.min(k,n-k);let key=n+"/"+k;if(Ccache.has(key))return Ccache.get(key);let v=1n;for(let i=1;i<=k;i++)v=v*BigInt(n-i+1)/BigInt(i);Ccache.set(key,v);return v}
function increment(N,K,m,N0,N1){if(!m)return [0n,1n];let key=[N,K,m,N0,N1].join("/");if(cache.has(key))return cache.get(key);
 let den=C(N,m),mass=0n,num=0n;for(let z=Math.max(0,m-(N-K));z<=Math.min(m,K);z++){let p=C(K,z)*C(N-K,m-z);mass+=p;num+=p*BigInt(Math.max((m-z)*N1,z*N0))}A(mass===den,"mass");
 let q=F(num*BigInt(N)-den*BigInt(m*Math.max((N-K)*N1,K*N0)),den*BigInt(N)*BigInt(2*N0*N1));A(q[0]>=0n,"positive");cache.set(key,q);return q}
let fixture_cases=0,fixture_permutations=0;
for(let N=1;N<=8;N++)for(let K=0;K<=N;K++){let N0=N-K+1,N1=K+2,words=[];for(let w=0;w<2**N;w++)if(w.toString(2).split("1").length-1===K)words.push(w);
for(let m=0;m<=N;m++){let tot=0;for(let w of words){let z=0;for(let j=0;j<m;j++)z+=(w>>j)&1;tot+=Math.max((m-z)*N1,z*N0)+Math.max((N-m-(K-z))*N1,(K-z)*N0)-Math.max((N-K)*N1,K*N0);fixture_permutations++}
let a=F(BigInt(tot),BigInt(words.length*2*N0*N1)),b=add(increment(N,K,m,N0,N1),increment(N,K,N-m,N0,N1));A(a[0]===b[0]&&a[1]===b[1],"brute");fixture_cases++}A(increment(N,K,N,N0,N1)[0]===0n,"parent")}
let out=[],sizes=[2,256,1024,4096],names=["LAST","WORD8","WORD8-AV","WORD8-AVRP"];
for(let lo of [2015,2016,2017,2018,2019,2020]){let tr=cases.filter(x=>x.d<Date.UTC(lo,0,1)),N0=tr.filter(z=>!z.y).length,N1=tr.length-N0;
let fs=sizes.map(k=>[Array(k).fill(0),Array(k).fill(0)]);
for(let z of tr){let keys=[z.l,z.k>>4,z.k>>4<<2 | ((z.k%16)>>2),z.k];for(let j=0;j<4;j++)fs[j][z.y][keys[j]]++}
function maxba(f){return .5*sum(f[0].map((v,i)=>Math.max(v/N0,f[1][i]/N1)))}
let base=maxba(fs[0]);
for(let j=0;j<4;j++){let f=fs[j],by=Array.from({length:4},()=>[0n,1n]),nby=[0,0,0,0],support=0;
for(let i=0;i<sizes[j];i++){let m=f[0][i]+f[1][i];if(!m)continue;support++;let l=j<=1?i%2:j===2?(i>>2)%2:(i>>4)%2,N=fs[0][0][l]+fs[0][1][l],K=fs[0][1][l],k=m===1?0:m<=5?1:m<=10?2:3;by[k]=add(by[k],increment(N,K,m,N0,N1));nby[k]+=m}
let g=val(by.reduce(add,[0n,1n])),a=maxba(f);out.push({lo,name:names[j],n:tr.length,support,observed_train:a,expected_null:base+g,expected_gain:g,observed_gain:a-base,expected_fraction:a>base?g/(a-base):null,expected_gain_by_cell_size:by.map(val),origins_by_cell_size:nby})}
}return{fixture_cases,fixture_permutations,cache_size:cache.size,result:out}}
if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(run(require("fs").readFileSync(process.argv[2],"utf8")),null,2));