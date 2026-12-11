function depth(p,first=false){let cache=new Map();function dp(l,r){if(l>=r)return 0;let key=8*l+r;if(cache.has(key))return cache.get(key);let h=99,top=Math.max(...p.slice(l,r));for(let i=l;i<r;i++)if(p[i]===top){h=Math.min(h,1+Math.max(dp(l,i),dp(i+1,r)));if(first)break;}cache.set(key,h);return h;}return dp(0,p.length);}
function scan(w){let prior=0,base=0;for(let n=1;n<=w.length;n++){
 const a=w.slice(0,n).map(x=>Math.floor(x/3)), ids=a.map((_,i)=>i).sort((i,j)=>a[i]-a[j]||i-j);
 const p=ids.map(i=>w[i]%3);const min=depth(p),b=Math.ceil(Math.log2(n+1));
 if(n>=4&&prior===base&&min>b&&a[n-1]>Math.min(...a.slice(0,-1))&&a[n-1]<Math.max(...a.slice(0,-1)))return {n,min,b,greedy:depth(p,true),r:ids.indexOf(n-1)};
 prior=min;base=b;
}return null;}
function audit(){let counts={},bags={},collision=null,greedyBetter=0,noOrder=null,flat=0;
 for(let i=0;i<59049;i++){
 const w=Array.from({length:5},(_,j)=>Math.floor(i/9**j)%9),z=scan(w);
 if(z){counts[z.n]=(counts[z.n]??0)+1;if(z.greedy<z.min)throw Error('optimal');if(z.greedy>z.min)greedyBetter++;if(JSON.stringify(scan(w.slice(0,z.n)))!==JSON.stringify(z))throw Error('causal');}
 if(w.every(x=>x%3===w[0]%3)){if(z)throw Error('flat priority');flat++;}
 if(!collision){let k=w.slice().sort((x,y)=>x-y).join(',');bags[k]??={};bags[k][z?'yes':'no']??={w,z};if(bags[k].yes&&bags[k].no)collision=bags[k];}
 }return {total:59049,counts,greedyWorseAtEvent:greedyBetter,flat,collision};
}
if(typeof module!=='undefined'&&require.main===module)console.log(JSON.stringify(audit(),null,2));