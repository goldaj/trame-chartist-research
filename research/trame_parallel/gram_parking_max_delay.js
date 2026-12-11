function park(w){let busy=0,total=0,max=0;for(let p of w){let i=p;while(i<5&&(busy&(1<<i)))i++;if(i===5)return null;busy|=1<<i;total+=i-p;max=Math.max(max,i-p);}return {busy,total,max};}
function cut(w){let previous=true;for(let n=1;n<=w.length;n++){let p=w.slice(0,n),a=park(p),b=park(p.slice().reverse());
 if(!a||!b){if(!!a!==!!b)throw Error('feasible');return null;}
 if(a.busy!==b.busy||a.total!==b.total)throw Error('histogram result changed');
 if(n>=3&&previous&&a.max!==b.max)return {n,sum:a.total,forward:a.max,reverse:b.max};
 previous=a.max===b.max;
 }return null;}
function audit(){let counts={},bags={},collision=null,fullFail=0,constant=0;
 for(let i=0;i<3125;i++){let w=Array.from({length:5},(_,j)=>Math.floor(i/5**j)%5),r=cut(w);
 if(!park(w))fullFail++;
 if(r){counts[r.n]=(counts[r.n]??0)+1;if(JSON.stringify(r)!==JSON.stringify(cut(w.slice(0,r.n))))throw Error('causal');}
 if(w.every(x=>x===w[0])){if(r)throw Error('constant');constant++;}
 if(!collision){let k=w.slice().sort((x,y)=>x-y).join('');bags[k]??={};bags[k][r?'yes':'no']??={w,r};if(bags[k].yes&&bags[k].no)collision=bags[k];}
 }return{total:3125,fullFail,counts,constant,collision};
}
if(typeof module!=='undefined'&&require.main===module)console.log(JSON.stringify(audit(),null,2));