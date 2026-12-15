// Run with Node.js. Synthetic administrative and visibility clocks.
function audit(){
  const stats=Object.fromEntries(['naive','floor','cert','no_upper','receipt'].map(x=>[x,
    {early:0,late:0,active:0,unknown:0,overall:0}]));
  function tally(k,g,truth){
    const t=stats[k];t.overall++;
    if(g===null)t.unknown++;
    else if(g){t.active++; if(!truth)t.early++;}
    else if(truth)t.late++;
  }
  for(let r=0;r<=5;r++)for(let f=0;f<=5;f++){
    const L=Math.max(r,f),U=L+2;
    for(let a=L;a<=U;a++) for(let t=0;t<=9;t++){
      const truth=t>=a,cert=t<L?false:t<U?null:true;
      if(L!==Math.max(f,r))throw Error('clock exchange');
      if(cert!==null&&cert!==truth)throw Error('invalid certificate');
      tally('naive',t>=r,truth);tally('floor',t>=L,truth);
      tally('cert',cert,truth);tally('no_upper',t<L?false:null,truth);
      tally('receipt',truth,truth);
    }
  }
  return stats;
}
console.log(JSON.stringify(audit(),null,2));
