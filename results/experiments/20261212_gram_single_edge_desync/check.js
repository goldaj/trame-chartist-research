function pair(w, reset) {
  let prev=-2, mask=0;
  for(let i=0;i<12;i++)
    if(((w>>i)&1) && i-prev>1 && !(reset && i%4===3)) {prev=i;mask|=1<<i;}
  return mask;
}
function count(w){let k=0;for(;w;w&=w-1)k++;return k;}
function inspect(){
  let data={};
  for(let reset of [false,true]){
    let maxChanged=0,maxReach=0,far=0,nloss=0,maxLoss=0,sLoss=0;
    for(let w=0;w<4096;w++){
      let m=pair(w,reset);
      let loss=count(pair(w,false))-count(m);
      nloss+=loss>0;maxLoss=Math.max(maxLoss,loss);sLoss+=loss;
      for(let j=0;j<12;j++){
        let diff=m^pair(w^(1<<j),reset);
        if(diff & ((1<<j)-1)) throw Error("noncausal");
        if(diff){
          let reach=31-Math.clz32(diff)-j;
          far += reach>=4;
          maxReach=Math.max(maxReach,reach);
          maxChanged=Math.max(maxChanged,count(diff));
        }
      }
    }
    data[reset]={maxChanged,maxReach,far,nloss,maxLoss,sLoss};
  }
  return data;
}
console.log(JSON.stringify(inspect()));
