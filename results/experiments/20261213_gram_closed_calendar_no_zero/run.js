console.log(JSON.stringify((() => {
  const pattern=[];
  for(let m=1;m<16;m++) if(m.toString(2).replaceAll('0','').length<=2)pattern.push(m);
  const c={words:0,calendars:pattern.length,decisions:0,changed:0,nonzeroPairs:0,nonzeroChanged:0,oneHole:{n:0,changed:0},twoHoles:{n:0,changed:0}};
  const eq=x=>x.at(-1)===x.at(-2);
  for(let j=0;j<243;j++){
    const word=Array.from({length:5},(_,k)=>Math.floor(j/3**k)%3-1);
    c.words++;
    for(const m of pattern){
      const truth=[],fill=[];
      const typ=(m&(m-1))===0?'oneHole':'twoHoles';
      for(let t=0;t<5;t++){
        if(t && (m&(1<<(t-1)))) fill.push(0);
        if(t>=2){
          const z=eq(truth)!==eq(fill);
          c.decisions++; c.changed+=z;
          c[typ].n++; c[typ].changed+=z;
          if(truth.at(-1)!==0&&truth.at(-2)!==0){c.nonzeroPairs++;c.nonzeroChanged+=z;}
        }
        truth.push(word[t]);fill.push(word[t]);
      }
    }
  }
  if(c.calendars!==10||c.decisions!==7290||eq([1,1])===eq([1,1,0]))throw Error('fixture');
  return c;
})(), null, 2));
