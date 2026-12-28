// Run with Node.js or evaluate run() in a JavaScript runtime. No market data.
function sign(x){return (x>0)-(x<0)}
function content(w){let N=0,S=0;for(const x of w){N+=x;S+=N}const q=w.slice().sort((a,b)=>a-b),n=q.length;return [N, n%2?q[(n-1)/2]:q[n/2-1]+q[n/2],2*S-(n+1)*N]}
function emit(w,mode){if(w.length<3)return 0;const [N,M,C]=content(w);if(w.length===8||sign(N)*sign(mode?C:M)<0)return 1+Number(sign(M)===sign(C));return 0}
function legal(w,mode){for(let i=3;i<=w.length;i++)if(emit(w.slice(0,i),mode))return false;return true}
function candidates(w){const points=new Set([0]);for(const x of w){points.add(x);points.add(-x)}if(w.length){const [N,,C]=content(w);points.add(-N);points.add(Math.floor((C+N)/w.length))}const a=[...points].sort((a,b)=>a-b);return [...new Set([a[0]-1,...a.flatMap(x=>[x,x+1])])].sort((a,b)=>a-b)}
function states(w,mode,values){const m=[0,0,0];for(const x of values)m[emit([...w,x],mode)]|=x>0?2:1;return m}
function* words(A,n){if(!n){yield [];return}for(const w of words(A,n-1))for(const x of A)yield [...w,x]}
function run(){const out={prefixes:0,tests:0,legal:0,brute_values:0,groups:{},examples:{}};const all=new Map();for(const [A,max] of [[[-2,-1,0,1,2],6],[[-4,-2,-1,0,1,2,4],4],[[-1,0,1],7]])for(let n=0;n<=max;n++)for(const w of words(A,n))all.set(w.join(","),w);
for(const w of all.values()){out.prefixes++;for(let mode=0;mode<2;mode++){if(!legal(w,mode))continue;out.legal++;const v=candidates(w),a=states(w,mode,v),B=Math.max(32,...v.map(Math.abs))+2,b=states(w,mode,Array.from({length:2*B+1},(_,i)=>i-B));out.brute_values+=2*B+1;out.tests++;if(a.some((x,i)=>x!==b[i]))throw Error("partition mismatch");const k=w.length+":"+mode;const o=out.groups[k]??={legal:0,deterministic:0,event_count:[0,0,0],exclusive_direction:[0,0,0],patterns:[]};o.legal++;const count=a.filter(x=>x).length;if(count===1)o.deterministic++;for(let e=0;e<3;e++){if(a[e])o.event_count[e]++;if(a[e]===1||a[e]===2){o.exclusive_direction[e]++;out.examples[k+":"+e+":"+a[e]]??={prefix:w,mode,event:e,target:a[e]===2?"up":"not up"}}}if(!o.patterns.includes(a.join(',')))o.patterns.push(a.join(','));}}
return out}
if(typeof module!=="undefined"&&require.main===module)console.log(JSON.stringify(run(),null,2));
