function run(raw){
const A=(x,m)=>{if(!x)throw Error(m)};let h=0xcbf29ce484222325n;for(let i=0;i<raw.length;i++)h=((h^BigInt(raw.charCodeAt(i)))*0x100000001b3n)&0xffffffffffffffffn;A(h.toString(16)==="8bc16902c74ab2e0","hash");
const rows=raw.trimEnd().split("\n").slice(1).map(l=>{let a=l.split(",");return {d:Date.parse(a[0].replace(" ","T")),o:+a[1],h:+a[2],l:+a[3],c:+a[4]}});A(rows.length===3653&&rows[0].d===Date.UTC(2012,0,1)&&rows.at(-1).d===Date.UTC(2021,11,31),"dates");A(rows.every((r,i)=>r.l>0&&r.l<=Math.min(r.o,r.c)&&Math.max(r.o,r.c)<=r.h&&(!i||r.d-rows[i-1].d===86400000)),"grid");

const sum=a=>a.reduce((x,y)=>x+y,0);function rng(seed){return()=>{seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return(seed>>>0)/4294967296}}


function optimum(a,b){let n0=sum(a),n1=sum(b);A(n0>0&&n1>0,"classes");return sum(a.map((x,i)=>Math.max(n1*x,n0*b[i])))/(2*n0*n1)}
let fixtures=0;for(let i=0;i<3**8;i++){let q=i,v=[];for(let j=0;j<8;j++){v.push(q%3);q=Math.floor(q/3)}let a=v.slice(0,4),b=v.slice(4),n0=sum(a),n1=sum(b);if(!n0||!n1)continue;let best=0;for(let m=0;m<16;m++){let n=0;for(let j=0;j<4;j++)n+=(m>>j)&1?n0*b[j]:n1*a[j];best=Math.max(best,n/(2*n0*n1))}A(Math.abs(best-optimum(a,b))<1e-12,"cell maximum");fixtures++}
const rr=rows.filter(z=>z.d<Date.UTC(2020,0,1)),u=rr.map((r,i)=>i?+(r.c>rr[i-1].c):0);
let cases=[];for(let t=10;t<rr.length-1;t++){let word=0;for(let j=0;j<8;j++)word=2*word+u[t-j];cases.push({year:new Date(rr[t+1].d).getUTCFullYear(),y:u[t+1],word,last:u[t]})}
function cells(xs,labels,k){let a=[Array(k).fill(0),Array(k).fill(0)];for(let i=0;i<xs.length;i++)a[labels[i]][k===2?xs[i].last:xs[i].word]++;return a}
let out=[],checks=0;
for(let hi of [2015,2016,2017,2018,2019,2020]){
let xs=cases.filter(x=>x.year<hi),y=xs.map(x=>x.y),groups=[];
for(let yr=2012;yr<hi;yr++)for(let last=0;last<2;last++){let ix=xs.flatMap((x,i)=>x.year===yr&&x.last===last?[i]:[]);if(ix.length)groups.push({ix,labels:ix.map(i=>y[i])})}
let a=cells(xs,y,256),last=optimum(...cells(xs,y,2)),obs=optimum(...a)-last,support=a[0].map((x,i)=>x+a[1][i]),nulls=[];
for(let mode of ["PERM","ROT"]){let gen=rng(20261228+hi+(mode==="ROT"?100:0)),vals=[];
for(let j=0;j<1000;j++){let l=y.slice();for(let g of groups){let z=g.labels.slice();if(mode==="PERM"){for(let i=z.length-1;i>0;i--){let k=Math.floor(gen()*(i+1));[z[i],z[k]]=[z[k],z[i]]}}else{let k=Math.floor(gen()*z.length);z=z.slice(k).concat(z.slice(0,k))}
A(sum(z)===sum(g.labels),"group labels");for(let i=0;i<g.ix.length;i++)l[g.ix[i]]=z[i];checks++}
A(Math.abs(optimum(...cells(xs,l,2))-last)<1e-12,"LAST invariant");vals.push(optimum(...cells(xs,l,256))-last)}
vals.sort((a,b)=>a-b);nulls.push({mode,median:(vals[499]+vals[500])/2,q95:vals[949],frac_ge:vals.filter(v=>v>=obs-1e-12).length/1000})}
out.push({hi,train:xs.length,classes:[y.length-sum(y),sum(y)],last,word8:last+obs,gain:obs,observed:support.filter(v=>v>0).length,rare:support.filter(v=>v>0&&v<=5).length,singletons:support.filter(v=>v===1).length,nulls})
}
return {fixtures,checks,windows:out};
}
if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(run(require("fs").readFileSync(process.argv[2],"utf8")),null,2));
