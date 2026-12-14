const rng=s=>()=>{s^=s<<13;s^=s>>>17;s^=s<<5;return (s>>>0)/4294967296};
const r=rng(4396766);
const gauss=()=>Math.sqrt(-2*Math.log(Math.max(r(),1e-12)))*Math.cos(2*Math.PI*r());
const result={};
for(const regime of ['null','informative']){
 const S={};
 for(const n of ['raw',...['common','separate','restore'].flatMap(x=>[.5,1,2].map(z=>x+'_'+z))])S[n]={n:0,correctA:0,correctB:0,agree:0,goodAgree:0,repair:0,harm:0,correct:0,oracle:0};
 for(let j=0;j<50000;j++){
  const g=gauss(),h=gauss(),a=gauss(),b=gauss(),success=r()<.55;
  for(const y of [1,-1]){
   const A=y*(.18+a),B=y*(.18+b),R=success?y:-y;
   const update=(name,a,b)=>{
     a=a>0?1:-1;b=b>0?1:-1;const s=S[name],eq=a===b,q=eq?a:R;
     s.n++;s.correctA+=+(a===y);s.correctB+=+(b===y);s.agree+=+eq;s.goodAgree+=+(eq&&a===y);
     s.repair+=+(q===y&&R!==y);s.harm+=+(q!==y&&R===y);s.correct+=+(q===y);s.oracle+=+(!eq||R===y);
   };
   update('raw',A,B);
   for(const z of [.5,1,2]){
    const v=y*(z*g-(regime==='informative'?.35:0)), w=y*(z*h-(regime==='informative'?.35:0));
    update('common_'+z,A-v,B-v);update('separate_'+z,A-v,B-w);
    const x=A-v+v,x1=B-v+v;
    if((x>0)!==(A>0)||(x1>0)!==(B>0))throw Error('restore failed');
    update('restore_'+z,x,x1);
   }
  }
 }
 for(const v of Object.values(S)){
  v.ba=v.correct/v.n;v.agree_ba=v.goodAgree/v.agree;v.coverage=v.agree/v.n;
  v.corr=2*v.coverage-1;v.oracle_ba=v.oracle/v.n;
 }
 result[regime]=S;
}
console.log(JSON.stringify(result,null,2));