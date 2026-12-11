function count(n){const o=Array(1<<n).fill(0),r=o.slice();for(const ring of [false,true]){
 for(let p=0;p<(1<<(ring?n:n+2));p++){let q=0;
 for(let j=0;j<n;j++){let i=ring?j:j+1;
 const l=ring?(i+n-1)%n:i-1, s=ring?(i+1)%n:i+1;
 const b=((p>>l)&1)+((p>>i)&1)+((p>>s)&1)>=2;
 if(b)q|=1<<j;}
 (ring?r:o)[q]++;
 }}return {o,r};}
const P=Array.from({length:11},(_,n)=>n>=2?count(n):null);
function cut(w){let prior=false;for(let n=2;n<=w.length;n++){
 const word=w.slice(0,n).reduce((s,x,j)=>s+(x<<j),0),a=P[n].o[word],b=P[n].r[word];
 if(b>0&&a===0)throw Error('ring embeds in open');
 if(n>=4&&a>0&&b===0&&prior)return {n,a,b};
 prior=b>0;
 }return null;}
function audit(){let counts={},bags={},collision=null,flat=0;
 for(let i=0;i<1024;i++){let w=Array.from({length:10},(_,k)=>(i>>k)&1),z=cut(w),t=cut(w.map(x=>1-x));
 if(JSON.stringify(z)!==JSON.stringify(t))throw Error('mirror');
 if(w.every(x=>x===w[0])){if(z)throw Error('constant');flat++;}
 if(z){counts[z.n]=(counts[z.n]??0)+1;
  if(JSON.stringify(z)!==JSON.stringify(cut(w.slice(0,z.n))))throw Error('causal');}
 if(!collision){let k=w.reduce((x,y)=>x+y);bags[k]??={};bags[k][z?'yes':'no']??={w,z};if(bags[k].yes&&bags[k].no)collision=bags[k];}
 }return{total:1024,counts,flat,collision};
}
if(typeof module!=='undefined'&&require.main===module)console.log(JSON.stringify(audit(),null,2));