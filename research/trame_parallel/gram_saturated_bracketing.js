const op=(x,y)=>Math.max(-2,Math.min(2,x+y));
const cache=new Map();
function states(w){const k=w.join(',');if(cache.has(k))return cache.get(k);
 const z=new Set();if(w.length===1)z.add(w[0]);else for(let i=1;i<w.length;i++)for(const a of states(w.slice(0,i)))for(const b of states(w.slice(i)))z.add(op(a,b));
 const a=[...z].sort((a,b)=>a-b);cache.set(k,a);return a;
}
function cut(w){for(let n=4;n<=w.length;n++){const q=w.slice(0,n),l=q.reduce(op),r=q.reduceRight(op),s=states(q);const g=Math.sign(l);
 if(g!==0&&g===Math.sign(r)&&s.some(x=>Math.sign(x)===-g))return {n,l,r,s,sum:q.reduce((a,b)=>a+b)};}return null;}
function audit(){let counts={},bags={},collision=null,constants=0,reflection=0;
for(let i=0;i<15625;i++){let w=Array.from({length:6},(_,j)=>Math.floor(i/5**j)%5-2),r=cut(w),t=cut(w.map(x=>-x));
 if(r){counts[r.n]=(counts[r.n]??0)+1;if(JSON.stringify(r)!==JSON.stringify(cut(w.slice(0,r.n))))throw Error('causal');}
 if((r?.n??0)!==(t?.n??0))throw Error('reflection');if(r){if(r.l!==-t.l||r.r!==-t.r)throw Error('reflection sign');reflection++;}
 if(w.every(x=>x===w[0])){if(r)throw Error('constant');constants++;}
 if(!collision){let k=w.slice().sort((x,y)=>x-y).join(',');bags[k]??={};bags[k][r?'yes':'no']??={w,r};if(bags[k].yes&&bags[k].no)collision=bags[k];}
}return{total:15625,counts,constants,reflection,collision};
}
if(typeof module!=='undefined'&&require.main===module)console.log(JSON.stringify(audit(),null,2));