// Run with Node.js. Centered one-hot uniform fixtures, 25 words.
const A=[[0,0],[1,0],[-1,0],[0,1],[0,-1]];
const N=25;
const dot=(a,b)=>a.reduce((s,v,i)=>s+v*b[i],0);
const diff=(a,b)=>a.map((v,i)=>v-b[i]);
const norm=x=>x.map(v=>v/Math.sqrt(dot(x,x)));
function run(){
  const X=A.flatMap(a=>A.map(b=>[...a,...b]));
  const y=X.map(([a,b,c,d])=>a*d-b*c), u=Array(N).fill(1);
  const cols=[0,1,2,3].map(i=>norm(X.map(x=>x[i])));
  const joint=[...cols.slice(0,3),norm(y)];
  function evaluate(Q){
    for(let i=0;i<4;i++){
      if(Math.abs(dot(Q[i],u))>1e-12)throw Error('centering');
      for(let j=0;j<4;j++)if(Math.abs(dot(Q[i],Q[j])-Number(i===j))>1e-12)throw Error('orthogonality');
    }
    const p=y.map((_,k)=>Q.reduce((s,q)=>s+dot(q,y)*q[k],0));
    const W=X.map((_,i)=>u.map((_,k)=>Number(i===k)-1/N));
    let total=0,lost=0;
    for(const w of W){
      total+=dot(w,w);
      const zz=w.map((_,k)=>Q.reduce((s,q)=>s+dot(q,w)*q[k],0)), d=diff(w,zz);
      lost+=dot(d,d);
    }
    return {dimension:4,reconstruction_error:lost/N,fraction_variance_retained:1-lost/total,
            target_mse:dot(diff(y,p),diff(y,p))/N,
            target_projections:Q.map(q=>dot(q,y))};
  }
  return {words:N,eigenvalues:{uniform_centered_nonzero:1/N,multiplicity:N-1,zero:1},
    marginal:evaluate(cols),oriented_control:evaluate(joint)};
}console.log(JSON.stringify(run(),null,2));
