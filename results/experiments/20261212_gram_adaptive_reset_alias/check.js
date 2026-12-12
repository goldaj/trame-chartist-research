function pair(w, reset) {
  let prev=-2, mask=0, run=0;
  for(let i=0;i<12;i++){
    const yes=(w>>i)&1;
    if(!yes){run=0;continue;}
    run++;
    if(reset==='adaptive' && run===4){run=0;continue;}
    if(i-prev>1 && !(reset==='fixed' && i%4===3)) {prev=i;mask|=1<<i;}
  }
  return mask;
}
function count(w){let k=0;for(;w;w&=w-1)k++;return k;}
function inspect(){
  let data={};
  for(let reset of ['off','fixed','adaptive']){
    let maxChanged=0,maxReach=0,far=0,nloss=0,maxLoss=0,sLoss=0,witness;
    for(let w=0;w<4096;w++){
      let m=pair(w,reset);
      if(reset==='adaptive' && m!==pair(w,'off'))throw Error('not an alias');
      let loss=count(pair(w,'off'))-count(m);
      nloss+=loss>0;maxLoss=Math.max(maxLoss,loss);sLoss+=loss;
      for(let j=0;j<12;j++){
        let diff=m^pair(w^(1<<j),reset);
        if(diff & ((1<<j)-1)) throw Error("noncausal");
        if(diff){
          let reach=31-Math.clz32(diff)-j;
          far += reach>=4;
          if(reach>maxReach){maxReach=reach;witness=[w.toString(2).padStart(12,'0').split('').reverse().join(''),j];}
          maxChanged=Math.max(maxChanged,count(diff));
        }
      }
    }
    data[reset]={maxChanged,maxReach,far,nloss,maxLoss,sLoss,witness};
  }
  return data;
}
console.log(JSON.stringify(inspect()));
