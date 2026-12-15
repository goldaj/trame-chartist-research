// Run with Node.js. Finite stock-flow fixtures, not a financial series.
const sgn=x=>Math.sign(x)||0;
function cert(s,B,knownBreak=null){
 const lo=Math.max(-4,s-B),hi=Math.min(4,s+B);
 if(lo>hi)return null;
 const x=[];
 for(let f=lo;f<=hi;f++) if(knownBreak===null||Number(s!==f)===knownBreak) x.push(sgn(f));
 return x.length&&x.every(k=>k===x[0])?x[0]:null;
}
function run(){
 let n=0,raw_wrong=0,n_cert=0,flag_cert=0,n_mix=0,naive_cert_mix=0,false_cert_mix=0,safe_cert_mix=0;
 let example=null;
 for(let f=-4;f<=4;f++)for(let b=-3;b<=3;b++){
  const s=f+b; n++;
  if(sgn(s)!==sgn(f))raw_wrong++;
  const r=cert(s,3),t=cert(s,3,Number(b!==0));
  if(r!==null){n_cert++;if(r!==sgn(f))throw Error('wrong cert');}
  if(t!==null){flag_cert++;if(t!==sgn(f))throw Error('wrong flag cert');}
  for(const oldRevision of [-1,1]){
    n_mix++;
    const mixed=s-oldRevision, naive=cert(mixed,3), safe=cert(mixed,4);
    if(naive!==null){naive_cert_mix++;if(naive!==sgn(f)){false_cert_mix++;example??={f,b,oldRevision,s,mixed,naive,safe};}}
    if(safe!==null){safe_cert_mix++;if(safe!==sgn(f))throw Error('wrong corrected cert');}
  }
 }
 return {n,raw_wrong,n_cert,flag_cert,n_mix,naive_cert_mix,false_cert_mix,safe_cert_mix,example};
}
console.log(JSON.stringify(run(),null,2));
