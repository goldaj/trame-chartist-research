const pairs=[];
for(let a=0;a<=4;a++)for(let b=a;b<=4;b++){
  const r=[];
  for(let x=2*a-1;x<=2*a+1;x++)
    for(let y=2*b-1;y<=2*b+1;y++)if(x<=y)r.push(y-x);
  const lo=Math.max(0,2*(b-a)-2),hi=2*(b-a)+2;
  if(Math.min(...r)!==lo||Math.max(...r)!==hi)throw Error('bounds');
  pairs.push({d:b-a,lo,hi,r});
}
let cs={pairs:0,rawMove:0,certain:0,ambiguous:0,rawZero:0,zeroPossibleOther:0};
for(let a of pairs)for(let b of pairs){
  const lo=b.lo-a.hi,hi=b.hi-a.lo;
  const exact=a.r.flatMap(x=>b.r.map(y=>y-x));
  if(Math.min(...exact)!==lo||Math.max(...exact)!==hi)throw Error('delta');
  cs.pairs++;
  if(b.d===a.d){cs.rawZero++;cs.zeroPossibleOther+=(lo!==hi);continue}
  cs.rawMove++;
  if(lo>0||hi<0)cs.certain++;else cs.ambiguous++;
}
let medMoves=0,medCertain=0;
for(let a=0;a<=4;a++)for(let b=0;b<=4;b++){
  if(a===b)continue;
  medMoves++;medCertain+=Math.abs(a-b)>1;
}
console.log({cs,medMoves,medCertain});