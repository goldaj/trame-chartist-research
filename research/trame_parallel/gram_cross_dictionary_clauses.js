// GRAM: direction of two cross-dictionary minimum phrase counts.
function cost(word,source){
  const best=Array(word.length+1).fill(Infinity);best[0]=0;
  let max=1;
  for(let j=1;j<=word.length;j++)for(let i=0;i<j;i++)
    if(j-i===1||source.includes(word.slice(i,j))){
       best[j]=Math.min(best[j],1+best[i]);max=Math.max(max,j-i);
    }
  return [best[word.length],max]
}
function measure(w){
 const h=w.length/2,a=w.slice(0,h),b=w.slice(h);
 let [x,l]=cost(a,b),[y,m]=cost(b,a);if(l!==m)throw Error('shared factor length');
 return [x,y,l]
}
function cut(w){
 for(let n=6;n<=Math.min(w.length,10);n+=2){
    let [x,y,l]=measure(w.slice(0,n));if(x!==y&&l>=2)return [n,Math.sign(y-x),x,y,l];
 }
 return [0,0,0,0,0]
}
function audit(){
 let bins={},signs={},seen={},causal=0,exchange=0,fixture=null;
 for(let i=0;i<3**10;i++){
    const w=i.toString(3).padStart(10,'0'), [n,d,c,e,L]=cut(w);
    bins[n]=(bins[n]??0)+1;
    if(!n)continue;
    signs[d]=(signs[d]??0)+1;
    const z=w.slice(0,n),a=z.slice(0,n/2),b=z.slice(n/2);
    const [u,v,M]=measure(b+a);
    if(u!==e||v!==c||M!==L)exchange++;
    const key=[n,a[0],a.at(-1),b[0],b.at(-1),[...a].sort().join(''),[...b].sort().join(''),L].join(':');
    if(!fixture&&seen[key]?.d===-d)fixture=[seen[key],{w:z,d,c,e,L}];
    seen[key]={w:z,d,c,e,L};
    for(let k of ['00','11','22'])if(String(cut(z+k))!==String([n,d,c,e,L]))causal++;
 }
 if(!fixture||causal||exchange)throw Error('failed synthetic preconditions');
 return {fixtures:3**10,bins,signs,fixture,causal,exchange};
}
if(typeof require!=='undefined'&&typeof module!=='undefined'&&require.main===module)console.log(JSON.stringify(audit(),null,2));
