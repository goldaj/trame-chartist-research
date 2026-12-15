'use strict';
function ok(c){if(!c)throw Error('assert')}
const U=0, keys=(s)=>[...new Set(s)].sort((a,b)=>a-b);
function walk(n,vals){
 if(n===0)return [[]];
 return walk(n-1,vals).flatMap(a=>vals.map(v=>[...a,v]));
}
function label(g,f){
 let p=0;
 for(let j=0;j<g.length;j++){p+=g[j]-f[j];if(Math.abs(p)>=3)return Math.sign(p)*(j+1);}
 return U;
}
function automaton(g,fxByStep=g.map(()=>[-1,0,1])){
 let pos=new Set([0]),closed=new Set();const history=[[U]];
 for(let j=0;j<g.length;j++){
  const n=new Set();
  for(const p of pos)for(const fx of fxByStep[j]){
   const x=p+g[j]-fx;
   if(Math.abs(x)>=3)closed.add(Math.sign(x)*(j+1));else n.add(x);
  }
  pos=n;history.push(keys([...closed,...(pos.size?[U]:[])]));
 }
 return history;
}
function status(s){return s.length===1&&s[0]!==U?s[0]:U;}
function sameSide(s){return s.length>0&&s[0]!==U&&s.every(k=>Math.sign(k)===Math.sign(s[0]))?Math.sign(s[0]):0;}
function main(){
 let cert=0,side=0,allWrong=0,amb=0,unsafe=0,naive=0,none=0,examples={};
 let checks=0, prefix=0;
 for(const g of walk(4,[-2,-1,0,1,2])){
  const got=automaton(g);
  for(let i=0;i<=g.length;i++){
   const a=g.slice(0,i);
   const one=keys(walk(i,[-1,0,1]).map(f=>label(a,f)));
   ok(JSON.stringify(one)===JSON.stringify(got[i]));checks++;
   if(status(got[i])){ok(got.slice(i).every(s=>status(s)===status(got[i])));prefix++;}
  }
  const s=got.at(-1),q=status(s),ns=label(g,[0,0,0,0]),sig=sameSide(s);
  cert+=Number(q!==0);side+=Number(sig!==0&&q===0);none+=Number(s.length===1&&s[0]===0);
  if(ns){
   naive++;if(!s.includes(ns))allWrong++;
   if(s.includes(ns)&&s.length>1)amb++;
   if(ns!==q)unsafe++;
  }
  if(sig!==0&&q===0&&!examples.sideKnownTimeUnknown)examples.sideKnownTimeUnknown={g,labels:s};
  if(ns&&ns!==q&&!examples.nominalNotCertified)examples.nominalNotCertified={g,labels:s,ns};
 }
 const anchored=automaton([-2,-2,2,2],[[0],[0],[-1,0,1],[-1,0,1]]);
 ok(status(anchored[2])===-2&&status(anchored[3])===-2&&status(anchored[4])===-2);
 return {known_fx_positive_control:anchored,paths:625,fx_paths_each:81,checks,prefix,certified_exact:cert,side_only:side,certified_no_pass:none,naive_tokens:naive,naive_tokens_not_certified:unsafe,naive_impossible_exact:allWrong,naive_possible_but_ambiguous:amb,examples}
}

console.log(JSON.stringify(main(),null,2));
