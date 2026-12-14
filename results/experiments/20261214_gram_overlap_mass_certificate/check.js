const N=4, W=[];
for(let i=0;i<N;i++)for(let j=i+1;j<=N;j++)W.push(((1<<j)-1)^((1<<i)-1));
const stats={n:0,plain:0,certified:0,plainOppUnion:0,certOppUnion:0,plainUnionNeutral:0,certUnionNeutral:0,badCertificate:0,distinctOnly:{n:0,plain:0,certified:0,plainOppUnion:0,certOppUnion:0,plainUnionNeutral:0,certUnionNeutral:0}};
let example=null,strict={nonzero:0,opposite:0,neutral:0}, strictExample=null;
function push(s,p,c,u){
 s.n++;s.plain+=p!==0;s.certified+=c!==0;
 s.plainOppUnion+=p*u<0;s.certOppUnion+=c*u<0;
 s.plainUnionNeutral+=p!==0&&u===0;s.certUnionNeutral+=c!==0&&u===0;
}
for(let m=0;m<2**N;m++){
 const a=Array.from({length:N},(_,i)=>(m>>i)&1?1:-1);
 const net=w=>a.reduce((z,s,i)=>z+((w>>i)&1?s:0),0);
 for(const x of W)for(const y of W)for(const z of W){
  const O=[x,y,z], S=O.map(w=>Math.sign(net(w)));
  const p=Math.sign(S.reduce((d,s)=>d+s,0));
  const ok=[-1,1].filter(s=>[[0,1],[0,2],[1,2]].some(([i,j])=>S[i]===s&&S[j]===s&&(O[i]&O[j])===0));
  if(ok.length>1)throw Error('opposite certificates');
  const c=ok[0]||0,u=Math.sign(net(x|y|z));
 const s0=[-1,1].find(s=>S.filter(v=>v===s).length>=2)||0;
 strict.nonzero+=!!s0; strict.opposite+=s0*u<0;strict.neutral+=!!s0&&u===0;
 if(s0*u<0&&!strictExample)strictExample={a,O,S,s0,c,u};
  if(c && c!==p)stats.badCertificate++;
  push(stats,p,c,u);
  if(new Set(O).size===3){
   push(stats.distinctOnly,p,c,u);
   if(p*u<0&&!example)example={a,O,S,p,c,u};
  }
 }
}
console.log(JSON.stringify({stats,example,strict,strictExample}));
