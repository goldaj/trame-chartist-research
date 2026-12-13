console.log(JSON.stringify((() => {
  function check(x){if(!x)throw Error('fixture');}
  const out=[];
  for(const r of [-1,1]) for(const a of [-1,0,1]) for(const b of [-1,0,1]){
    const mean=(a+b)/2, interact=r*(a-b)/2;
    const c=r===1?a:b, e=r===1?b:a;
    check(c===mean+interact && e===mean-interact);
    if(a!==b)out.push({r,a,b,c,e,interact,y:interact>0});
  }
  function fit(g){
    const rows=out.map(x=>[1,...g(x)]);
    const n=rows[0].length;
    const q=Array.from({length:n},(_,i)=>Array.from({length:n+1},(_,j)=>rows.reduce((s,v,k)=>s+v[i]*(j===n?(out[k].y?1:-1):v[j]),0)+(i===j&&i>0?1:0)));
    for(let i=0;i<n;i++){
      const p=q[i][i];check(Math.abs(p)>1e-12);
      q[i]=q[i].map(v=>v/p);
      for(let j=0;j<n;j++)if(j!==i){const c=q[j][i];q[j]=q[j].map((v,k)=>v-c*q[i][k]);}
    }
    const coeff=q.map(v=>v[n]);
    const pred=rows.map(v=>v.reduce((sum,z,i)=>sum+z*coeff[i],0)>1e-12);
    return {accuracy:pred.filter((v,i)=>v===out[i].y).length/out.length,coeff};
  }
  const arms={
    plain:fit(v=>[v.r,v.a,v.b]),
    routedOnly:fit(v=>[v.c]),
    routedAndUnselected:fit(v=>[v.c,v.e]),
    interaction:fit(v=>[v.r,v.a,v.b,v.interact]),
  };
  check(arms.plain.accuracy===.5 && arms.interaction.accuracy===1 && arms.routedAndUnselected.accuracy===1);
  return {cases:18,nonTies:out.length,arms};
})(), null, 2));
