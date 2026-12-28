function continuous(){
const A=(x,m)=>{if(!x)throw Error(m)};
const facts=[1];for(let n=1;n<=8;n++)facts[n]=facts[n-1]*n;
const states=n=>Array.from({length:2**n},(_,i)=>i.toString(2).padStart(n,"0"));
function ku(w){let k=0,u=0,z=0,r=0;for(let i=0;i<w.length;i++){if(w[i]==="1"){k++;u+=z;r+=i+1}else z++}A(u===r-k*(k+1)/2,"rank identity");return[k,u]}
const tables=[];let checks=0;
for(let n=1;n<=8;n++){let groups=Array.from({length:n+1},()=>[]);for(let w of states(n)){let [k,u]=ku(w);groups[k].push(u);let [kr,ur]=ku([...w].reverse().join(""));A(kr===k&&ur===k*(n-k)-u,"reverse");checks++}
tables[n]=groups.map((g,k)=>{let counts=Array(k*(n-k)+1).fill(0);for(let u of g)counts[u]++;return counts.map((c,u)=>{A(c===counts[counts.length-1-u],"symmetry");return {count:c,tail:counts.reduce((s,q,j)=>s+(Math.abs(2*j-k*(n-k))>=Math.abs(2*u-k*(n-k))?q:0),0),den:g.length}})})
}
function hit(w,m){let n=w.length,[k,u]=ku(w);if(n<4||k<2||n-k<2)return false;let p=tables[n][k][u];return p.tail*m<=p.den}
function dp(N,m){let alive=new Map([["",1]]),hits=0,stops=[],rows=[];
for(let n=1;n<=N;n++){let next=new Map,closed=0;for(let [w,v] of alive)for(let rank=0;rank<n;rank++)for(let bit of ["0","1"]){let z=w.slice(0,rank)+bit+w.slice(rank);if(hit(z,m))closed+=v;else next.set(z,(next.get(z)||0)+v)}
hits=hits*2*n+closed;let den=facts[n]*2**n;A([...next.values()].reduce((s,x)=>s+x,0)+hits===den,"mass");
// Fixed reading at this length: each binary rank assignment represents n! paths.
let fixed=states(n).filter(w=>hit(w,m)).length*facts[n];rows.push({n,den,first_hit:closed,cumulative_hit:hits,fixed_hit:fixed,alive_states:next.size});stops[n]=closed;alive=next;
}return {m,N,rows,forced:rows[N-1].den-hits}}
function perms(a){if(a.length===0)return [[]];return a.flatMap((x,i)=>perms(a.filter((_,j)=>i!==j)).map(p=>[x,...p]))}
let bruteChecks=0,brute=[];
for(let m of [5,10]){let N=6,by=Array(N+1).fill(0),survive=0;
for(let p of perms(Array.from({length:N},(_,i)=>i)))for(let b of states(N)){let first=0;for(let n=4;n<=N;n++){let ind=Array.from({length:n},(_,i)=>i).sort((i,j)=>p[i]-p[j]);let w=ind.map(i=>b[i]).join("");if(hit(w,m)){first=n;break}}if(first)by[first]++;else survive++;bruteChecks++}
let d=dp(N,m);for(let n=1;n<=N;n++){let factor=facts[N]/facts[n]*2**(N-n);A(by[n]===d.rows[n-1].first_hit*factor,"independent first-hit");}A(survive===d.forced,"independent survival");brute.push({m,by,survive});
}
let out=[5,10].map(m=>dp(8,m));return {checks,bruteChecks,brute,out,conditional_distributions:tables.slice(1).map((g,i)=>({n:i+1,k:g.map((v,k)=>({k,counts:v.map(x=>x.count),den:v[0].den}))}))}
}

function run(){
const d=continuous(),A=(x,m)=>{if(!x)throw Error(m)};
function comb(m,n){if(m<n)return 0n;let a=1n;for(let i=1;i<=n;i++)a=a*BigInt(m-i+1)/BigInt(i);return a}
function ku(w){let k=0,u=0;for(let i=0;i<w.length;i++)if(w[i]===1){k++;u+=i+1}return [k,u-k*(k+1)/2]}
const tab=new Map;for(let n=1;n<=8;n++)for(let k=2;k<=n-2;k++){let g=[];for(let a=0;a<2**n;a++){let w=Array.from({length:n},(_,i)=>(a>>i)&1),[j,u]=ku(w);if(j===k)g.push(u)}for(let u of new Set(g))tab.set([n,k,u].join("/"),[g.filter(v=>Math.abs(2*v-k*(n-k))>=Math.abs(2*u-k*(n-k))).length,g.length])}
function hit(w,th){if(w.length<4||w.includes(0)||new Set(w.map(Math.abs)).size!==w.length)return false;
let [k,u]=ku(w.slice().sort((x,y)=>Math.abs(x)-Math.abs(y)).map(x=>+(x>0)));if(k<2||w.length-k<2)return false;let p=tab.get([w.length,k,u].join("/"));return th*p[0]<=p[1]}
function distribution(m,z,th,N){let row=d.out.find(x=>x.m===th).rows,base=BigInt(2*m+z),den=base**BigInt(N),first=[];let total=0n,mean=0n;
for(let n=1;n<=N;n++){let paths=comb(m,n)*BigInt(row[n-1].first_hit)*base**BigInt(N-n);first.push(paths);total+=paths;mean+=paths*BigInt(n)}
A(total<=den,"mass");mean+=(den-total)*BigInt(N);return {first,total,den,forced:den-total,mean}}
let brute=0,bc=[];
for(let m of [2,3,4,5])for(let z of [0,1]){let alph=Array.from({length:m},(_,i)=>i+1).flatMap(x=>[-x,x]);if(z)alph.push(0);let N=6,B=alph.length,w=[],c={5:Array(N).fill(0),10:Array(N).fill(0)},cnt=0;
function rec(){if(w.length===N){cnt++;for(let th of [5,10])for(let n=4;n<=N;n++)if(hit(w.slice(0,n),th)){c[th][n-1]++;break}return}for(let a of alph){w.push(a);rec();w.pop()}}rec();
for(let th of [5,10]){let e=distribution(m,z,th,N);A(c[th].every((v,i)=>BigInt(v)===e.first[i]),"enumeration");bc.push({m,z,threshold:th,words:cnt,first:c[th]});brute+=cnt}
}
const out=[];for(let th of [5,10])for(let z of [0,1]){let prior=0;for(let m of [2,4,5,6,8,16,32]){let q=distribution(m,z,th,8),p=Number(q.total)/Number(q.den);A(p+1e-14>=prior,"monotonic");prior=p;const s=Object.fromEntries(Object.entries(q).map(([k,v])=>[k,Array.isArray(v)?v.map(String):String(v)]));out.push({m,z,threshold:th,...s,prob:p,early:Number(q.total-q.first[7])/Number(q.den),duration:Number(q.mean)/Number(q.den)})}}
return {brute_word_thresholds:brute,brute:bc,out,continuous:d.out}
}if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(run(),null,2));