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

function certificate(p,S){
 let best=[0,1],w=null;
 for(let a of S)if(a[0]<p[0])for(let b of S)if(b[0]>p[0]){
    const len=b[0]-a[0],exc=(b[0]-p[0])*a[1]+(p[0]-a[0])*b[1]-p[1]*len;
    if(exc*best[1]>best[0]*len){best=[exc,len];w=[a,b]}
 }
 return {best,w}
}
function auditChord(){
 let checks=0,nonSupported=0,conflict=0,redundancy=0,bins={},closures=0,planar={};
 for(let i=0;i<16**4;i++){
    const word=[i>>>12,(i>>>8)&15,(i>>>4)&15,i&15],S=grid(word);
    for(let p of pareto(S)){
       const q=certificate(p,S),a=!supported(p,S);
       if(a)nonSupported++;
       if(a!==Boolean(q.w))conflict++;
       checks++;
    }
    let n=0;
    for(let k=3;k<=4;k++){
       const pre=word.slice(0,k-1),f=frontier(word.slice(0,k));
       if(frontier(pre).length===0&&f.length===1&&f[0]===word[k-1]){
          n=k;
          if(cut(word)!==k)redundancy++;
          break;
       }
    }
    if(n){closures++;
      const p=vals(word[n-1]),q=certificate(p,grid(word.slice(0,n)));
      const [a,b]=q.best, g=(a,b)=>b?g(b,a%b):a;
      const d=g(a,b),key=a/d+'/'+b/d;
      bins[key]=(bins[key]??0)+1;
      if(!planar[key])planar[key]={word:word.slice(0,n).map(vals),chord:q.w,ratio:key};
    }
 }
 if(conflict||redundancy||closures!==364)throw Error('certificate disagreement');
 return {fixtures:16**4,checks,nonSupported,conflict,redundancy,bins,closures,planar};
}
if(typeof require!=='undefined'&&typeof module!=='undefined'&&require.main===module)console.log(JSON.stringify(auditChord(),null,2));
