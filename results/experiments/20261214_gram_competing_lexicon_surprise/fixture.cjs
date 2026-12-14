function run(w){
  let x=0,win=1,fix=1,fixedSum=0,oracle=0,cost={adapt:0,fixed:0,repeat:0,alternate:0};
  const b=[];
  for(let i=1;i<w.length;i++){
    const s=w[i]===w[i-1]?1:-1; // +1 supports repeat
    for(const [k,v] of Object.entries({adapt:win,fixed:fix,repeat:1,alternate:-1}))cost[k]+=v===s?1:3;
    x+=s;fixedSum+=s;
    if(Math.abs(x)>=2){win=Math.sign(x);b.push([i,win]);x=0;}
    if(i%4===0){oracle+=8-Math.abs(fixedSum);fix=Math.sign(fixedSum)||fix;fixedSum=0;}
  }
  oracle+=2*((w.length-1)%4)-Math.abs(fixedSum);
  return {b,cost,oracle};
}
let cmp=0,bounds=0,ex={n:0,adapt:0,fixed:0,oracle:0};
for(let k=0;k<4096;k++){
  const w=Array.from({length:12},(_,i)=>(k>>i)&1);
  const a=run(w);
  if(JSON.stringify(a)!==JSON.stringify(run(w.map(x=>1-x))))throw Error('mirror');
  for(let n=1;n<=12;n++){
    if(JSON.stringify(run(w.slice(0,n)).b)!==JSON.stringify(a.b.filter(([i])=>i<n)))throw Error('prefix');
    cmp++;
  }
  bounds+=a.b.length;
  ex.n+=11;ex.adapt+=a.cost.adapt;ex.fixed+=a.cost.fixed;ex.oracle+=a.oracle;
}
let seed=20261214;
const sample=(n)=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return (seed>>>16)%n;};
let cases=512,ns=0,cost={},oracle=0,adaptiveWins=0,adaptiveLoses=0;
for(let k=0;k<cases;k++){
 const w=[sample(2)];let mode=1,left=3+sample(17);
 while(w.length<257){
   const same=(sample(100)<80)===(mode===1);
   w.push(same?w.at(-1):1-w.at(-1));
   if(--left===0){mode*=-1;left=3+sample(17);}
 }
 const a=run(w);ns+=w.length-1;oracle+=a.oracle;
 adaptiveWins+=Number(a.cost.adapt<a.cost.fixed);adaptiveLoses+=Number(a.cost.adapt>a.cost.fixed);
 for(const [name,v] of Object.entries(a.cost))cost[name]=(cost[name]||0)+v;
}
console.log(JSON.stringify({ex,cmp,bounds,regime:{n:ns,cost,oracle,adaptiveWins,adaptiveLoses,cases}}));
