const steps=[1,2,4,8],med=a=>{const b=[...a].sort((a,b)=>a-b),mid=b.length>>1;return b.length%2?b[mid]:(b[mid-1]+b[mid])/2};
const C=v=>[Math.sign(v.reduce((a,x,j)=>a+(2*j-5)*x,0)),Math.sign(med(v.slice(3))-med(v.slice(0,3))),Math.sign(v[5]-med(v))];
const out={n:0,naive_exact:0,position_unknown:{full:0,correct:0,fields:[0,0,0]},position_known:{full:0,correct:0,fields:[0,0,0]}};
const code=(v)=>C(v).join(":");
const check=(g,truth,tag)=>{
 const z=[...new Set(g.map(v=>code(v.slice(1))))];
 if(!z.includes(truth.join(":")))throw Error('missing true');
 const dst=out[tag];
 if(z.length===1){dst.full++;dst.correct+= +(z[0]===truth.join(":"));}
 const decode=z.map(a=>a.split(":").map(Number));
 for(let j=0;j<3;j++)if(decode.every(y=>y[j]===truth[j]))dst.fields[j]++;
};
const run=(v)=>{
 const truth=C(v.slice(1));
 for(let j=0;j<6;j++){
  const obs=[...v.slice(0,j),v[j]+v[j+1],...v.slice(j+2)];
  const all=[];let known=[];
  for(let k=0;k<6;k++){
   if(obs.some((value,h)=>h!==k&&!steps.includes(value)))continue;
   for(const a of steps)if(steps.includes(obs[k]-a)){
    const vv=[...obs.slice(0,k),a,obs[k]-a,...obs.slice(k+1)];
    all.push(vv);if(k===j)known.push(vv);
   }
  }
  out.n++;out.naive_exact+= +(code(obs)===truth.join(":"));
  check(all,truth,"position_unknown");check(known,truth,"position_known");
 }
};
const walk=(v=[])=>v.length===7?run(v):steps.forEach(x=>walk([...v,x]));walk();
console.log(JSON.stringify(out,null,2));
