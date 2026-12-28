function run(){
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
if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(run(),null,2));