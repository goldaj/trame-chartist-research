const sign=Math.sign;
let total=0,moves=0,ambiguous=0,opposite=0;
for(let w=0;w<256;w++){
 const trades=Array.from({length:8},(_,k)=>100+2*((w>>k)&1));
 const q=trades.map(p=>{
   const a=[100,102], b=[p-1,p+1], c=[p-2,p], d=p===100?[100,104]:[98,102];
   for(let [bid,ask] of [a,b,c,d])if(p<bid||p>ask||ask<=bid)throw Error('not compatible');
   for(let [bid,ask] of [a,d])if((p===bid)!==(p===100)||(p===ask)!==(p===102))throw Error('side mismatch');
   return [a,b,c,d].map(([bid,ask])=>(bid+ask)/2);
 });
 const mid=q[q.length-1].map((x,i)=>sign(x-q[0][i]));
 const p=sign(trades.at(-1)-trades[0]);
 total++;if(p){moves++;ambiguous+=mid[0]===0&&mid[1]===p&&mid[2]===p;opposite+=mid[3]===-p;}
}
console.log({total,moves,ambiguous,opposite});