/* Synthetic GRAM: first balanced return with zero temporal centroid. */
function scan(w){
  let s=0,m=0,n=0,base=0,strict=0;
  let time=0;
  for(let k=0;k<w.length;k++){
    const x=w[k];
    if(x===0)continue;
    s+=x;m+=(k+1)*x;n++;time+=n*x;
    if(n>=4&&s===0){if(!base)base=k+1;if(!strict&&m===0)strict=k+1;}
  }
  return {base,strict,nonzeroMoment:time};
}
function demand(x){if(!x)throw Error('fixture failed');}
function audit(){
  demand(scan([1,-1,-1,1]).strict===4);
  demand(scan([1,-1,1,-1]).strict===0);
  demand(scan([1,0,-1,-1,1]).strict===0);
  let rows={n:12,words:0,cutsBase:0,cutsStrict:0,delay:0,alias:0,endReturn:0,endCentered:0,prefixChecks:0,
    lengths:Array.from({length:13},()=>[0,0]),activeAtStrict:Array(13).fill(0)};
  const N=3**rows.n;
  for(let v=0;v<N;v++){
    let u=v;const w=Array.from({length:rows.n},()=>{const x=u%3-1;u=Math.floor(u/3);return x});
    const {base,strict}=scan(w);rows.words++;
    if(base){rows.cutsBase++;rows.lengths[base][0]++;}
    if(strict){rows.cutsStrict++;rows.lengths[strict][1]++;rows.activeAtStrict[w.slice(0,strict).filter(Boolean).length]++;}
    if(strict>base)rows.delay++;
    if(base>0&&strict===base)rows.alias++;
    let s=w.reduce((x,y)=>x+y,0),m=w.reduce((x,y,i)=>x+y*(i+1),0);
    if(w.filter(Boolean).length>=4&&s===0){rows.endReturn++;if(m===0)rows.endCentered++;}
    if(v%73===0){for(let k=0;k<=w.length;k++){const a=scan(w.slice(0,k));
      demand(a.base===(base<=k?base:0)&&a.strict===(strict<=k?strict:0));rows.prefixChecks++;}
      demand(scan(w.map(x=>-x)).strict===strict);
    }
  }
  return rows;
}
if(typeof process!=="undefined")console.log(JSON.stringify(audit(),null,2));
