console.log(JSON.stringify((() => {
  function count(c0,c1,p) {
    const d=[0,0],h=[0,0];
    for(let r=0;r<=1;r++) for(let y=0;y<=1;y++){
      const n=(r===y?4:1),c=r===1?c1:c0;
      d[y]+=n*20000;
      h[y]+=n*((100-c)*100+2*c*(r===y?p:100-p));
    }
    return {d,h,ba:(h[0]/d[0]+h[1]/d[1])/2};
  }
  let exact=0;
  const min={}, grid=[];
  for(let c=0;c<=100;c+=5){
    min[c]=null;
    for(let p=0;p<=100;p+=5){
      const o=count(c,c,p),expected=50000+3*c*(2*p-100);
      if(o.h[0]!==expected || o.h[1]!==expected || o.d[0]!==100000 || o.d[1]!==100000)throw Error('formula');
      if(o.h[0]+o.h[1]>=120000 && min[c]===null)min[c]=p;
      if(Math.abs(o.ba+count(c,c,100-p).ba-1)>1e-14)throw Error('mirror');
      grid.push(o.ba);exact++;
    }
  }
  const a=count(0,100,100);
  if(a.h[0]!==40000||a.h[1]!==90000)throw Error('asymmetry');
  return {cases:exact,minimumAccuracyAt5PercentGrid:min,halfCoverage:count(50,50,100),quarterCoverage:count(25,25,100),asymmetric:a};
})(), null, 2));
