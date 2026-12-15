// Run with Node.js. Extracted CFTC public futures-only positions.
// Component order OI, producer L/S, swap L/S/Sp, managed L/S/Sp, other L/S/Sp, nonreportable L/S.
const first=[140662,4063,57561,61616,18979,5068,32606,20538,3252,5896,8902,10848,17313,15514];
const base=[143698,4680,69432,62081,8133,5490,32605,23488,3186,6044,7599,11115,18497,15255];
const last=[151451,5915,73488,64562,8410,5173,38864,27314,5615,5732,8031,9082,16508,14338];
const printed=[7753,1235,4056,2481,277,-317,6259,3826,2429,-312,432,-2033,-1989,-917];
function run(){
  if(!printed.every((q,i)=>q===last[i]-base[i])) throw Error('reconciliation');
  function pairs(x){
    const p=x[1]-x[2],s=x[3]-x[4],T=p+s;
    const net=p+s+x[6]-x[7]+x[9]-x[10]+x[12]-x[13];
    if(net!==0)throw Error('net sum');
    return [p,s,T,100*T/x[0]];
  }
  return {checked_fields:printed.length, nov_03:pairs(first), nov_09:pairs(base), nov_17:pairs(last),
    change_03_09:pairs(base).map((v,i)=>v-pairs(first)[i]),
    change_09_17:pairs(last).map((v,i)=>v-pairs(base)[i])};
}
console.log(JSON.stringify(run(),null,2));
