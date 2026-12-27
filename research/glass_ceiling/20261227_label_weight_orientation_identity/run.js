function run(raw){
let A=(x,m)=>{if(!x)throw Error(m)};
function terms(c){let [a,b,d,e]=c;return {ns:a+b,nl:d+e,as:b,al:e,N:a+b+d+e}}
function frac(q,rn,rd){let D=rd*q.ns+rn*q.nl;let A=rd*q.as+rn*q.al;return [q.N*A+2*D,(q.N+4)*D]}
function poly(q0,q1){ // numerator f1-f0 under prior2+2 and normalized class mass
let B=q=>q.N*q.as+2*q.ns,C=q=>q.N*q.al+2*q.nl;
return [(q0.N+4)*B(q1)*q0.ns-(q1.N+4)*B(q0)*q1.ns,
(q0.N+4)*(B(q1)*q0.nl+C(q1)*q0.ns)-(q1.N+4)*(B(q0)*q1.nl+C(q0)*q1.ns),
(q0.N+4)*C(q1)*q0.nl-(q1.N+4)*C(q0)*q1.nl]}
function diff(q0,q1,rn,rd){let f=frac(q0,rn,rd),g=frac(q1,rn,rd);return g[0]*f[1]-f[0]*g[1]}
function state(q0,q1,rn,rd){return Math.sign(diff(q0,q1,rn,rd))}
let fixtures=0,comparisons=0,flip=0,simpson=0,example=null;
for(let w=0;w<65536;w++){let x=Array.from({length:8},(_,i)=>(w>>(2*i))&3),q0=terms(x.slice(0,4)),q1=terms(x.slice(4));if(!q0.N||!q1.N)continue;let p=poly(q0,q1);for(let [n,d] of [[1,1],[4,1],[1,4],[2,1],[8,1]]){let exact=diff(q0,q1,n,d);A(exact===p[0]*d*d+p[1]*n*d+p[2]*n*n,"polynomial");comparisons++}
let s=state(q0,q1,1,1),t=state(q0,q1,4,1);if(s*t<0)flip++;
if(q0.ns&&q1.ns&&q0.nl&&q1.nl){let sm=Math.sign(q1.as*q0.ns-q0.as*q1.ns),lg=Math.sign(q1.al*q0.nl-q0.al*q1.nl);let pooled=Math.sign((q1.as+q1.al)*q0.N-(q0.as+q0.al)*q1.N);if(sm===lg&&sm*pooled<0){simpson++;if(!example)example={synthetic:x,small:sm,large:lg,pooled}}}
fixtures++;
}
let h=0xcbf29ce484222325n;for(let i=0;i<raw.length;i++)h=((h^BigInt(raw.charCodeAt(i)))*0x100000001b3n)&0xffffffffffffffffn;A(h.toString(16)==="8bc16902c74ab2e0","hash");
let rows=raw.trimEnd().split("\n").slice(1).map(l=>{let a=l.split(",");return {d:Date.parse(a[0].replace(" ","T")),c:+a[4]}});A(rows.length===3653&&rows[0].d===Date.UTC(2012,0,1)&&rows.at(-1).d===Date.UTC(2021,11,31),"dates");A(rows.every((r,i)=>r.c>0&&(!i||r.d-rows[i-1].d===86400000)),"grid");
let s=rows.slice(1).map((r,i)=>+(r.c>rows[i].c)),amp=rows.slice(1).map((r,i)=>Math.abs(Math.log(r.c/rows[i].c))),cases=[];for(let t=7;t<s.length-1;t++)cases.push({x:s[t],y:s[t+1],d:rows[t+2].d,g:amp[t+1]});
let out=[];for(let start of [2012,2018])for(let lo of [2015,2016,2017,2018,2019,2020]){if(lo<=start)continue;let tr=cases.filter(x=>x.d>=Date.UTC(start,0,1)&&x.d<Date.UTC(lo,0,1));let a=tr.map(x=>x.g).sort((a,b)=>a-b),med=a[Math.floor(a.length/2)];let b=[[0,0,0,0],[0,0,0,0]];for(let x of tr)b[x.y][2*+(x.g>med)+x.x]++;let q0=terms(b[0]),q1=terms(b[1]);let ord=state(q0,q1,1,1),big=state(q0,q1,4,1),small=state(q0,q1,1,4),p=poly(q0,q1);
let probs=(q,n,d)=>{let [a,b]=frac(q,n,d);return a/b};let d1=probs(q1,1,1)-probs(q0,1,1),d4=probs(q1,4,1)-probs(q0,4,1);let classEffects=[probs(q0,4,1)-probs(q0,1,1),probs(q1,4,1)-probs(q1,1,1)];A(Math.abs(d4-d1-(classEffects[1]-classEffects[0]))<1e-12,"identity");
out.push({start,train_end:lo-1,train:tr.length,orientation:[ord,big,small],flip:ord*big<0,delta_uniform:d1,delta_large:d4,class_effects:classEffects,stratum_signs:[Math.sign(q1.as*q0.ns-q0.as*q1.ns),Math.sign(q1.al*q0.nl-q0.al*q1.nl)],class_large_fraction:[q0.nl/q0.N,q1.nl/q1.N]})}
return {fixtures,comparisons,flip,simpson,example,train_only:out}}
if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(run(require("fs").readFileSync(process.argv[2],"utf8")),null,2));
