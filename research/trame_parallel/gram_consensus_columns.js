function audit() {
  const tuples=Array.from({length:27},(_,i)=>[i%3,Math.floor(i/3)%3,Math.floor(i/9)]);
  const cols=tuples.map(a=>[a,a.slice().sort((x,y)=>x-y)[1]]);
  const out=[];
  for(const k of [3,4]){
    let found=0,redundancyFail=0, ghost=0;
    for(let i=0;i<27**k;i++){
      let m=i, equal=7, contributors=0;
      for(let j=0;j<k;j++){
        const [a,v]=cols[m%27];m=Math.floor(m/27);
        let eq=0;
        for(let l=0;l<3;l++)if(a[l]===v)eq|=1<<l;
        equal&=eq;if(eq===1||eq===2||eq===4)contributors|=eq;
      }
      ghost+=Number(!equal);
      if(contributors===7){found++;redundancyFail+=Number(equal!==0);}
    }
    const predicted=27**k-3*25**k+3*23**k-21**k;
    if(found!==predicted||redundancyFail)throw Error('count or equivalence');
    out.push({k,total:27**k,strict:found,ghost,predicted,redundancyFail});
  }
  return out;
}
if(typeof process!=="undefined")console.log(JSON.stringify(audit(),null,2));
