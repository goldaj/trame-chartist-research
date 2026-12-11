const states=[[0,0]],seen=new Set(["0,0"]);let bad=0;
for(let i=0;i<states.length;i++){
  const [a,b]=states[i];
  for(const z of [-2,-1,1,2]){
    let u=a+z,v=b+z;
    if(Math.abs(u)>=3)u=0;
    if(Math.abs(v)>=5){bad+=u*v<0;v=0;}
    const k=[u,v].join(",");
    if(!seen.has(k)){seen.add(k);states.push([u,v]);}
  }
}
console.log(JSON.stringify({n:seen.size,bad,edges:4*seen.size}));