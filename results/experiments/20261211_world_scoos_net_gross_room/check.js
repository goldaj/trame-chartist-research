const pct=(n,d)=>100*n/d;
const run = ([up,down,n,roomUp,roomDown])=>({net:pct(up-down,n),gross:pct(up+down,n),roomNet:pct(roomUp-roomDown,n)});
console.log(JSON.stringify({march2017:run([1,1,22,3,0]),june2017:run([3,2,23,2,0])},null,2));