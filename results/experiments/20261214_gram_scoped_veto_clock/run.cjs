'use strict';
const assert=require('node:assert/strict');
function first(w,flat=false) {
 let armed=0;
 for(let i=0;i<w.length;i++){
   const k=w[i], b=1<<(flat?0:(k&1));
   if(k<2)armed|=b;else if(k<4)armed&=~b;else if(armed)return i+1;
 }
 return 0;
}
const groups=new Map();
let n=0,f=0,l=0,d=0,earlier=0,later=0,onlyLocal=0,onlyFlat=0;
for(let j=0;j<5**7;j++){
 let q=j,w=[];
 for(let i=0;i<7;i++){w.push(q%5);q=Math.floor(q/5);}
 const x=first(w),u=first(w,true),roles=w.map(k=>k===4?4:k&2);
 const ctr=[0,0,0,0,0];for(const k of w)ctr[k]++;
 const k=roles.join('')+'|'+ctr.join(',');
 let a=groups.get(k);
 if(!a){a=new Map();groups.set(k,a);}
 if(!a.has(x))a.set(x,w.map(k=>['A0','A1','V0','V1','F'][k]).join(' '));
 assert.equal(u,first(roles));assert.equal(x,first(w.map(k=>k===4?k:k^1)));
 for(let i=0;i<=7;i++){assert.equal(first(w.slice(0,i)),x && x<=i?x:0);}
 n++;l+=!!x;f+=!!u;d+=x!==u;earlier+=x&&u&&x<u?1:0;later+=x&&u&&x>u?1:0;onlyLocal+=!!x&&!u;onlyFlat+=!x&&!!u;
}
const nontrivial=[...groups].filter(([k,a])=>a.size>1);
assert.equal(later,0);assert.equal(onlyFlat,0);assert.equal(d,earlier+onlyLocal);
console.log(JSON.stringify({n,local:l,flat:f,different:d,different_both_emit_earlier:earlier,onlyLocal,same_roles_and_histogram_groups:groups.size,ambiguous_groups:nontrivial.length,fixture:[nontrivial[0][0],[...nontrivial[0][1]]]}));
