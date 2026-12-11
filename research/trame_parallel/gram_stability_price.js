function permutations(n){const p=[];function go(w,m){if(w.length===n){p.push(w);return;}for(let i=0;i<n;i++)if(!(m&(1<<i)))go([...w,i],m|(1<<i));}go([],0);return p;}
const P=[[],[],permutations(2),permutations(3),permutations(4)];
function cut(a,b){for(let n=2;n<=a.length;n++){const c=a.slice(0,n).map((x,i)=>b.slice(0,n).map((y,j)=>3*Math.abs(x-y)+Math.abs(i-j)));
let min=Infinity,stable=Infinity,num=0;for(const p of P[n]){const inv=[];p.forEach((v,i)=>inv[v]=i);const cost=p.reduce((s,j,i)=>s+c[i][j],0);min=Math.min(cost,min);
let blocks=false;for(let i=0;i<n;i++)for(let j=0;j<n;j++)if(c[i][j]<c[i][p[i]]&&c[i][j]<c[inv[j]][j])blocks=true;
if(!blocks){if(cost<stable){stable=cost;num=0;}if(cost===stable)num++;}
}if(!num)throw Error('finite shared preferences have a stable assignment');
if(stable>min)return {n,min,stable,num};}return null;}
function audit(){let counts={},gap={},bags={},collision=null,identity=0;for(let i=0;i<65536;i++){let z=Array.from({length:8},(_,j)=>(i>>(2*j))&3),a=z.slice(0,4),b=z.slice(4),r=cut(a,b);
 if(a.every((x,j)=>x===b[j])){if(r)throw Error('identity');identity++;}
 if(r){counts[r.n]=(counts[r.n]??0)+1;let d=r.stable-r.min;gap[d]=(gap[d]??0)+1;if(JSON.stringify(r)!==JSON.stringify(cut(a.slice(0,r.n),b.slice(0,r.n))))throw Error('causal');}
 if(!collision){const key=[a,b].map(x=>x.slice().sort((x,y)=>x-y).join('')).join(':');bags[key]??={};bags[key][r?'yes':'no']??={a,b,r};if(bags[key].yes&&bags[key].no)collision=bags[key];}
 }return {total:65536,identity,counts,gap,collision};}
if(typeof module!=='undefined'&&require.main===module)console.log(JSON.stringify(audit(),null,2));