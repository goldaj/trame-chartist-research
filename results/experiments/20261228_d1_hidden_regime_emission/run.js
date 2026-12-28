function run(raw){
const A=(x,m)=>{if(!x)throw Error(m)};let h=0xcbf29ce484222325n;for(let i=0;i<raw.length;i++)h=((h^BigInt(raw.charCodeAt(i)))*0x100000001b3n)&0xffffffffffffffffn;A(h.toString(16)==="8bc16902c74ab2e0","hash");
const rows=raw.trimEnd().split("\n").slice(1).map(l=>{let a=l.split(",");return {d:Date.parse(a[0].replace(" ","T")),o:+a[1],h:+a[2],l:+a[3],c:+a[4]}});A(rows.length===3653&&rows[0].d===Date.UTC(2012,0,1)&&rows.at(-1).d===Date.UTC(2021,11,31),"dates");A(rows.every((r,i)=>r.l>0&&r.l<=Math.min(r.o,r.c)&&Math.max(r.o,r.c)<=r.h&&(!i||r.d-rows[i-1].d===86400000)),"grid");

const sum=a=>a.reduce((x,y)=>x+y,0);function rng(seed){return()=>{seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return(seed>>>0)/4294967296}}

let norm=x=>{let s=sum(x);return x.map(v=>v/s)};
function forward(seq,m){let a=[],scale=[],prev=m.pi;
 for(let t=0;t<seq.length;t++){let pred=t===0?prev:[prev[0]*m.T[0][0]+prev[1]*m.T[1][0],prev[0]*m.T[0][1]+prev[1]*m.T[1][1]],z=pred.map((p,i)=>p*m.B[i][seq[t]]),s=sum(z);a.push(z.map(v=>v/s));scale.push(s);prev=a.at(-1)}
 return {a,scale,ll:sum(scale.map(Math.log))}}
function init(k,s){let B=[Array(k).fill(1),Array(k).fill(1)];for(let i=0;i<k;i++){let dir=k===2?i:Math.floor(i/2),amp=k===4?i%2:0;B[0][i]=s===0?(dir===0?2:1):(k===2?(dir===0?3:1):(amp===0?2:1));B[1][i]=s===0?(dir===1?2:1):(k===2?(dir===1?3:1):(amp===1?2:1))}
return {pi:[.5,.5],T:s===0?[[.90,.10],[.10,.90]]:[[.70,.30],[.30,.70]],B:B.map(norm)}}
function fit(seq,k,s){let m=init(k,s),n=seq.length;
for(let it=0;it<30;it++){let {a,scale}=forward(seq,m),b=Array.from({length:n},()=>[1,1]);
 for(let t=n-2;t>=0;t--)for(let i=0;i<2;i++)b[t][i]=(m.T[i][0]*m.B[0][seq[t+1]]*b[t+1][0]+m.T[i][1]*m.B[1][seq[t+1]]*b[t+1][1])/scale[t+1];
 let T=[[.5,.5],[.5,.5]],B=[Array(k).fill(.5),Array(k).fill(.5)],p=norm(a[0].map((x,i)=>x*b[0][i]));
 for(let t=0;t<n;t++){let g=norm(a[t].map((v,i)=>v*b[t][i]));for(let i=0;i<2;i++)B[i][seq[t]]+=g[i];
 if(t<n-1){let xi=[];for(let i=0;i<2;i++)for(let j=0;j<2;j++)xi.push(a[t][i]*m.T[i][j]*m.B[j][seq[t+1]]*b[t+1][j]);xi=norm(xi);for(let i=0;i<2;i++)for(let j=0;j<2;j++)T[i][j]+=xi[2*i+j]}}
 m={pi:p,T:T.map(norm),B:B.map(norm)};A(m.T.concat(m.B).every(q=>Math.abs(sum(q)-1)<1e-12),"normalized");
}
return m}
function pred(seq,te,m,k,prior){let a=forward(seq,m).a.at(-1),out=[];
for(let z of te){let q=[a[0]*m.T[0][0]+a[1]*m.T[1][0],a[0]*m.T[0][1]+a[1]*m.T[1][1]],p=0;for(let i=0;i<2;i++)p+=q[i]*(k===2?m.B[i][1]:m.B[i][2]+m.B[i][3]);out.push(balance(p,prior));a=norm(q.map((v,i)=>v*m.B[i][z]))}return out}
function balance(p,prior){let a=p/prior,b=(1-p)/(1-prior);return a/(a+b)}
let fixtures=0;
for(let k of [2,4])for(let s of [0,1]){let m=init(k,s);for(let code=0;code<k**4;code++){let seq=[],q=code;for(let j=0;j<4;j++){seq.push(q%k);q=Math.floor(q/k)}
let z=0;for(let u=0;u<16;u++){let h=Array.from({length:4},(_,j)=>(u>>j)&1),v=m.pi[h[0]]*m.B[h[0]][seq[0]];for(let t=1;t<4;t++)v*=m.T[h[t-1]][h[t]]*m.B[h[t]][seq[t]];z+=v}A(Math.abs(z-Math.exp(forward(seq,m).ll))<1e-12,"forward exhaustive");fixtures++}}
const rr=rows.map((z,i)=>i?Math.log(z.c/rows[i-1].c):0);
let cases=[];for(let t=10;t<rows.length-1;t++){let y=+(rows[t+1].c>rows[t].c),last=+(rows[t].c>rows[t-1].c);cases.push({y,last,amp:Math.abs(rr[t+1]),lastamp:Math.abs(rr[t]),d:rows[t+1].d})}
let names=["LAST","IID","OBS-JOINT","HMM-SIGN-A","HMM-SIGN-B","HMM-JOINT-A","HMM-JOINT-B"];
function lookup(tr,te,key,k){let f=[0,1].map(y=>{let a=Array(k).fill(4/k);for(let x of tr)if(x.y===y)a[key(x)]++;return norm(a)});return te.map(x=>f[1][key(x)]/(f[1][key(x)]+f[0][key(x)]))}
let out=[];
for(let lo of [2015,2016,2017,2018,2019,2020]){
 let hi=lo===2020?2022:lo+1,tr=cases.filter(x=>x.d<Date.UTC(lo,0,1)),te=cases.filter(x=>x.d>=Date.UTC(lo,0,1)&&x.d<Date.UTC(hi,0,1));
 let sorted=tr.map(x=>x.amp).sort((a,b)=>a-b),mid=sorted.length>>1,med=sorted.length%2?sorted[mid]:(sorted[mid-1]+sorted[mid])/2,prior=(sum(tr.map(x=>x.y))+.5)/(tr.length+1),em=x=>2*x.y+ +(x.amp>med),lastem=x=>2*x.last+ +(x.lastamp>med);
 let trS=tr.map(x=>x.y),teS=te.map(x=>x.y),trJ=tr.map(em),teJ=te.map(em);
 let ps=[lookup(tr,te,x=>x.last,2),te.map(()=>.5),lookup(tr,te,lastem,4)];
 let losses=[];
 for(let [k,s] of [[2,0],[2,1],[4,0],[4,1]]){let a=k===2?trS:trJ,b=k===2?teS:teJ,m=fit(a,k,s),p=pred(a,b,m,k,prior),mut=b.slice();mut[0]=(mut[0]+1)%k;let q=pred(a,mut,m,k,prior);A(p[0]===q[0],"predict before observation");mut=b.slice();mut[mut.length-1]=(mut.at(-1)+1)%k;q=pred(a,mut,m,k,prior);A(p.every((v,i)=>v===q[i]),"future invariant");ps.push(p);losses.push(-forward(a,m).ll/a.length)}
 let y=teS,ix=y.map((_,i)=>i),dec=ps.map(p=>p.map(v=>+(v>.5))),rng1=rng(20261228+lo);
 function ba(v,ii){let n=[0,0],k=[0,0];for(let i of ii){n[y[i]]++;k[y[i]]+=v[i]}return(k[0]/n[0]+k[1]/n[1])/2}
 let boots=Array.from({length:1000},()=>{let ii=[];while(ii.length<y.length){let k=Math.floor(rng1()*y.length);for(let j=0;j<30&&ii.length<y.length;j++)ii.push((k+j)%y.length)}return ii});
 let results=names.map((name,j)=>{let ok=dec[j].map((v,i)=>+(v===y[i]));function cmp(b){let diff=ok.map((v,i)=>v-+(dec[b][i]===y[i])),bt=boots.map(ii=>ba(diff,ii)).filter(Number.isFinite).sort((a,b)=>a-b);return {delta:ba(diff,ix),raw_delta:sum(diff)/diff.length,lower:bt[Math.floor(bt.length*.05)],repairs:[0,1].map(k=>diff.filter((v,i)=>v===1&&y[i]===k).length),harms:[0,1].map(k=>diff.filter((v,i)=>v===-1&&y[i]===k).length),flips:dec[j].filter((v,i)=>v!==dec[b][i]).length}}
 return {name,ba:ba(ok,ix),raw:sum(ok)/ok.length,balanced_nll:ba(ps[j].map((p,i)=>-Math.log(y[i]?p:1-p)),ix),vsLast:cmp(0),vsJoint:cmp(2)}});out.push({lo,hi,train:tr.length,n:y.length,classes:[0,1].map(k=>y.filter(v=>v===k).length),train_emission_nll:losses,results})}
return {fixtures,windows:out}}
if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(run(require("fs").readFileSync(process.argv[2],"utf8")),null,2));
