// GRAM: first observed non-dominated point with no supporting linear weight.
const vals=i=>[i>>2,i&3];
const le=([a,b],[c,d])=>a*d<=b*c;
function supported(p,S){
 let lo=[0,1],hi=[1,1];
 for(let q of S)if(q!==p){
    const x=p[0]-q[0],y=p[1]-q[1],g=x-y;
    if(g===0){if(y<0)return false;continue}
    const b=g>0?[-y,g]:[y,-g];
    if(g>0&&!le(b,lo))lo=b;
    if(g<0&&!le(hi,b))hi=b;
    if(!le(lo,hi))return false;
 }
 return true
}
function grid(w){return [...new Set(w)].map(vals)}
function pareto(S){return S.filter(p=>!S.some(q=>q!==p&&q[0]>=p[0]&&q[1]>=p[1]))}
function frontier(w){
 const S=grid(w);return pareto(S).filter(p=>!supported(p,S)).map(([x,y])=>4*x+y)
}
function cut(w){
 for(let n=3;n<=Math.min(w.length,4);n++){
   const pre=w.slice(0,n-1),f=frontier(w.slice(0,n));
   if(frontier(pre).length===0&&f.length===1&&f[0]===w[n-1]){
      const x=w[n-1]>>2,y=w[n-1]&3;
      if(x<=Math.max(...pre.map(i=>i>>2))&&y<=Math.max(...pre.map(i=>i&3)))return n;
   }
 }
 return 0
}
function audit(){
 const bins={},seen={};let collision=null,append=0;
 for(let i=0;i<16**4;i++){
    const word=[i>>>12,(i>>>8)&15,(i>>>4)&15,i&15],n=cut(word);
    bins[n]=(bins[n]??0)+1;
    if(n){for(let z of [0,5,10,15])if(cut(word.slice(0,n).concat(z))!==n)append++;}
    for(let k=3;k<=4;k++){
       if(n&&n<k)continue;
       const w=word.slice(0,k),a=w.map(i=>i>>2).sort(),b=w.map(i=>i&3).sort();
       const key=JSON.stringify([k,w.at(-1),a,b]);
       const r={points:w.map(vals),close:n===k,unsupported:frontier(w).map(vals),pareto:pareto(grid(w)).length};
       if(!collision&&seen[key]&&seen[key].close!==r.close&&seen[key].pareto===r.pareto)collision=[seen[key],r];
       seen[key]=r;
    }
 }
 if(!collision||append)throw Error('failed synthetic preconditions');
 return {fixtures:16**4,bins,collision,append};
}
if(typeof require!=='undefined'&&typeof module!=='undefined'&&require.main===module)console.log(JSON.stringify(audit(),null,2));
