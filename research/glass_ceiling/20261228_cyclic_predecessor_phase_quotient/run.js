function run(){
const assert=(x,m)=>{if(!x)throw Error(m)};
function word(u,k,n){let x=[];for(let i=0;i<n;i++){x.push(u%k);u=Math.floor(u/k)}return x}
function rot(w,j){return w.slice(j).concat(w.slice(0,j))}
function h(p,q,j,t){let e=0;for(let i=0;i<t;i++)e+=+(p[(i+j)%p.length]!==q[i]);return e}
function gcd(a,b){while(b)[a,b]=[b,a%b];return a}
let out=[],checks=0,witness=null;
for(let [k,min,max,n] of [[2,2,8,8],[3,2,5,6]]){let o={alphabet:k,previous_lengths:[min,max],current_length:n,words:0,pairs:0,rotation_counts:{},first_delay:{},fixed_triggers:0,cyclic_triggers:0,cyclic_only:0,phase0_only:0,phase_switch:0,largest_delay:0};
for(let l=min;l<=max;l++)for(let u=0;u<k**l;u++){let p=word(u,k,l),reps=[];let period=l;
for(let j=0;j<l;j++){if(j>0&&p.every((v,i)=>v===p[(i+j)%l]))period=Math.min(period,j);if(!reps.some(i=>String(rot(p,i))===String(rot(p,j))))reps.push(j)}
assert(reps.length===period&&l%period===0,"period quotient");checks++;o.words++;o.rotation_counts[period]=(o.rotation_counts[period]||0)+1;
for(let v=0;v<k**n;v++){let q=word(v,k,n),fixed=n,cyc=n;let ff=false,cc=false,old=null,sw=false,dead=false;
let counts=Array(l).fill(0);for(let t=1;t<=n;t++){for(let j=0;j<l;j++)counts[j]+=+(p[(t-1+j)%l]!==q[t-1]);
let m=Math.min(...counts),dedup=Math.min(...reps.map(j=>counts[j])),brute=Math.min(...Array.from({length:l},(_,j)=>h(p,q,j,t)));
assert(m===dedup&&m===brute&&m<=counts[0],"quotient");let best=counts.findIndex(e=>e===m);if(old!==null&&old!==best)sw=true;old=best;
if(t>=2&&counts[0]>=2&&!ff){fixed=t;ff=true}if(t>=2&&m>=2&&!cc){cyc=t;cc=true}
assert(!dead||m>=2,"absorbing");if(m>=2)dead=true;checks++}
assert(cyc>=fixed&&(!cc||ff),"inclusion fixed reference");checks++;o.pairs++;o.fixed_triggers+=+ff;o.cyclic_triggers+=+cc;o.cyclic_only+=+(cc&&!ff);o.phase0_only+=+(ff&&!cc);o.phase_switch+=+sw;
let d=cyc-fixed;o.first_delay[d]=(o.first_delay[d]||0)+1;if(d>o.largest_delay){o.largest_delay=d;witness={alphabet:k,p,q,fixed,cyc}}}
}out.push(o)}return {checks,scenarios:out,witness}}
if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(run(),null,2));