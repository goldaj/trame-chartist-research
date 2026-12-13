console.log(JSON.stringify((() => {
  const x=[[-1,-1],[-1,1],[1,-1],[1,1]];
  const y=x.map(([a,b])=>a*b>0);
  let best=0,bestABC=null,count=0;
  const score=p=>p.filter((v,k)=>v===y[k]).length;
  for(let a=-3;a<=3;a++)for(let b=-3;b<=3;b++)for(let c=-3;c<=3;c++){
    const s=score(x.map(([u,v])=>a*u+b*v+c>0));
    count++;if(s>best){best=s;bestABC=[a,b,c];}
  }
  const four=x.map(([a,b])=>{const p=Math.exp(a+b)+Math.exp(-a-b),n=Math.exp(a-b)+Math.exp(-a+b);return p/(p+n);});
  const tied=x.map(([a,b])=>{const z=Math.exp(bestABC[0]*a+bestABC[1]*b+bestABC[2]);return 2*z/(2*z+2);});
  if(count!==343||best!==3||score(four.map(p=>p>.5))!==4||score(tied.map(p=>p>.5))!==best)throw Error('fixture');
  return {count,best,bestABC,four,tied,truth:y,untiedCorrect:4,tiedCorrect:best};
})(), null, 2));
