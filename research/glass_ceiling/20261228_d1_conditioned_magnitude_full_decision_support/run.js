function run(raw){
const A=(x,m)=>{if(!x)throw Error(m)};let h=0xcbf29ce484222325n;for(let i=0;i<raw.length;i++)h=((h^BigInt(raw.charCodeAt(i)))*0x100000001b3n)&0xffffffffffffffffn;A(h.toString(16)==="8bc16902c74ab2e0","hash");
const rows=raw.trimEnd().split("\n").slice(1).map(l=>{let a=l.split(",");return {d:Date.parse(a[0].replace(" ","T")),o:+a[1],h:+a[2],l:+a[3],c:+a[4],v:+a[5]}});A(rows.length===3653&&rows[0].d===Date.UTC(2012,0,1)&&rows.at(-1).d===Date.UTC(2021,11,31),"dates");A(rows.every((r,i)=>Number.isFinite(r.v)&&r.v>=0&&r.l>0&&r.l<=Math.min(r.o,r.c)&&Math.max(r.o,r.c)<=r.h&&(!i||r.d-rows[i-1].d===86400000)),"grid");

const sum=a=>a.reduce((x,y)=>x+y,0);function rng(seed){return()=>{seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return(seed>>>0)/4294967296}}

function rank(a,s,x,flag){let p=0,e=0,n=0;for(let i=0;i<a.length;i++)if(flag===null||s[i]===flag){p+=+(a[i]<x);e+=+(a[i]===x);n++}return [p,e,n]}
function bin(z){return z[2]<4?3:Math.min(2,Math.floor(3*(2*z[0]+z[1])/(2*z[2])))}
function fields(a,s,x,sg){let all=rank(a,s,x,null),same=rank(a,s,x,sg),opp=rank(a,s,x,1-sg);A(all.every((v,i)=>v===same[i]+opp[i]),"partition");return [bin(all),bin(same),bin(opp),same[2]]}
let fixtures=0;for(let i=0;i<256;i++)for(let j=0;j<16;j++){let a=Array.from({length:8},(_,k)=>1+((i>>k)&1)),s=Array.from({length:8},(_,k)=>(j>>(k%4))&1),x=1+(i%3),sg=i%2;let b=fields(a,s,x,sg);A(String(b)===String(fields(a.map(v=>3*v+2),s,x*3+2,sg)),"strict transform");A(String(b)===String(fields(a,s.map(v=>1-v),x,1-sg)),"renaming");let rot=[s.at(-1),...s.slice(0,-1)];A(fields(a,rot,x,sg)[3]===b[3],"rotation count");fixtures++}
const rr=rows.map((r,i)=>i?Math.log(r.c/rows[i-1].c):0),sg=rows.map((r,i)=>i?+(r.c>rows[i-1].c):0),av=rr.map(Math.abs);
function key(t){let a=av.slice(t-32,t),s=sg.slice(t-32,t),x=sg[t],v=av[t],z=fields(a,s,v,x),rot=fields(a,[s.at(-1),...s.slice(0,-1)],v,x),lag=fields(av.slice(t-33,t-1),sg.slice(t-33,t-1),av[t-1],sg[t-1]);let count=z[3]<12?0:z[3]>20?2:1,compare=z[1]===3||z[2]===3?3:1+Math.sign(z[1]-z[2]);
return [x,3*x+z[0],4*x+z[1],4*x+z[2],16*x+4*z[1]+z[2],4*x+rot[1],4*x+rot[2],4*x+lag[1],3*x+count,4*x+compare]}
let cases=[];for(let t=34;t<rows.length-1;t++){cases.push({k:key(t),y:sg[t+1],d:rows[t+1].d})}
let names=["LAST","ALL","SAME","OPP","JOINT","ROT-SAME","ROT-OPP","LAG-SAME","COUNT","CONTRAST"],sizes=[2,6,8,8,32,8,8,8,6,8];
function det(f,k,a,N){let D=(k*f[1][a]+4)*(N[0]+4)-(k*f[0][a]+4)*(N[1]+4),den=(k*f[1][a]+4)*(N[0]+4)+(k*f[0][a]+4)*(N[1]+4);return [D,den]}
let out=[];for(let lo of [2015,2016,2017,2018,2019,2020]){let tr=cases.filter(x=>x.d<Date.UTC(lo,0,1)),N=[0,1].map(y=>tr.filter(x=>x.y===y).length);let fs=names.map((_,j)=>[0,1].map(y=>{let a=Array(sizes[j]).fill(0);for(let x of tr)if(x.y===y)a[x.k[j]]++;A(sum(a)===N[y],"class mass");return a}));
let base=[0,1].map(a=>det(fs[0],2,a,N)[0]>0);let tables=names.map((name,j)=>{let f=fs[j],k=sizes[j],diff=0,seen=0,pop=0,occ=0,ties=0,minall=Infinity,minseen=Infinity;
for(let a=0;a<k;a++){let [D,den]=det(f,k,a,N),p=f[0][a]+f[1][a],target=base[Math.floor(a/(k/2))],alignment=(target?1:-1)*D/den;minall=Math.min(minall,alignment);if(p){occ++;minseen=Math.min(minseen,alignment)}if(!D)ties++;if((D>0)!==target){diff++;if(p){seen++;pop+=p}}}
return {name,states:k,occupied:occ,diff_nominal:diff,diff_seen:seen,diff_unseen:diff-seen,train_population_differences:pop,ties,min_alignment_all:minall,min_alignment_seen:minseen}});out.push({lo,train:tr.length,classes:N,tables})}
return {fixtures,exact_states:out.reduce((s,w)=>s+w.tables.reduce((z,a)=>z+a.states,0),0),windows:out}}
if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(run(require("fs").readFileSync(process.argv[2],"utf8")),null,2));
