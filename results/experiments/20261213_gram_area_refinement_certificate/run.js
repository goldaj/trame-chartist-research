console.log(JSON.stringify((() => {
  function area(v){let r=0,s=0,a=0;for(const [x,y] of v){a+=r*y-s*x;r+=x;s+=y;}return a;}
  const path=[[1,4],[-3,1],[0,2],[5,1]];
  const fine=path.flatMap(v=>[v,v]);if(area(fine)!==4*area(path))throw Error('proportional refinement');
  const o={parents:0,splits:0,sameArea:0,signAmbiguous:0,allSameParents:0};
  let example;
  for(let p=-2;p<=2;p++)for(let v=0;v<=4;v++){
    const d=[];
    for(let k=Math.min(0,p);k<=Math.max(0,p);k++)for(let w=0;w<=v;w++){
      const fine=[[k,w],[p-k,v-w]],cross=k*(v-w)-w*(p-k);
      if(area(fine)!==cross)throw Error('determinant');
      d.push(cross);o.splits++;o.sameArea+=cross===0;
    }
    const a=Math.min(...d), b=Math.max(...d);
    o.parents++;o.signAmbiguous+=a<0&&b>0;o.allSameParents+=a===b;
    if(!example&&a<0&&b>0)example={p,v,a,b};
  }
  return {...o,example};
})(), null, 2));
