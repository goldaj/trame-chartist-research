function alloc(a,k){for(let x=0;x<=k;x++)for(let y=0;y<=k-x;y++){const z=k-x-y;if(x+y>=a[0]&&x+z>=a[1]&&y+z>=a[2])return true;}return false;}
function cut(w){const a=[0,0,0];let k=0,previous=false,seen=false;
for(let i=0;i<w.length;i++){a[i%3]+=w[i]&1;k+=(w[i]>>1)&1;
const separate=a.every(x=>x<=k);
const joint=separate&&a.reduce((s,x)=>s+x,0)<=2*k;
if(i>=4&&k>0&&a.every(x=>x>0)&&previous&&separate&&!joint&&!seen)return {n:i+1,k,a:a.slice(),gap:a.reduce((s,x)=>s+x,0)-2*k};
if(!separate||!joint)seen=true;
previous=k>0&&joint;
}return null;}
function audit(){let counts={},bags={},collision=null,checks=0,noDemand=0;
for(let i=0;i<65536;i++){let w=Array.from({length:8},(_,j)=>(i>>(2*j))&3),r=cut(w);let a=[0,0,0],k=0;
for(let j=0;j<w.length;j++){a[j%3]+=w[j]&1;k+=(w[j]>>1)&1;
const z=a.every(x=>x<=k)&&a.reduce((s,x)=>s+x,0)<=2*k;
if(z!==alloc(a,k))throw Error('joint test');checks++;}
if(w.every(x=>!(x&1))){if(r)throw Error('zero demand');noDemand++;}
if(r){counts[r.n]=(counts[r.n]??0)+1;if(JSON.stringify(r)!==JSON.stringify(cut(w.slice(0,r.n))))throw Error('causal');}
if(!collision){let k=w.slice().sort((x,y)=>x-y).join('');bags[k]??={};bags[k][r?'yes':'no']??={w,r};if(bags[k].yes&&bags[k].no)collision=bags[k];}
}return{total:65536,counts,checks,noDemand,collision};}
if(typeof module!=='undefined'&&require.main===module)console.log(JSON.stringify(audit(),null,2));