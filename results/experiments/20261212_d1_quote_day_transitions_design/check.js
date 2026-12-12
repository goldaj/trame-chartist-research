const DAY=86400, LATE=10800;
function block(x,expect){
  if(x.length<.75*expect)return null;
  let widths=[],p=0,both=0,one=0;
  for(let i=0;i<x.length;i++){
    const a=x[i];if(a.bid<=0||a.ask<a.bid||a.mark>a.available||!Number.isFinite(a.ask+a.bid))return null;
    widths.push(Math.log(Math.max(.00001,2*(a.ask-a.bid)/(a.ask+a.bid))));
    if(i===0)continue;
    const z=x[i-1];
    if(a.mark<=z.mark||a.available<z.available)return null;
    if(a.mark-z.mark!==60)continue;
    const sb=Math.sign(a.bid-z.bid),sa=Math.sign(a.ask-z.ask);
    p++;
    if(sb!==0&&sb===sa)both++;
    if((sb===0)!==(sa===0))one++;
  }
  if(!p)return null;
  widths.sort((a,b)=>a-b);
  const mid=Math.floor(widths.length/2);
  return {pairCount:p,fields:[widths.length%2?widths[mid]:(widths[mid]+widths[mid-1])/2,both/p,one/p]};
}
function vector(q,t){
  if(t%DAY!==0)throw Error('not UTC midnight');
  const a=block(q.filter(q=>q.available>=t-DAY&&q.available<t-LATE),1260);
  const b=block(q.filter(q=>q.available>=t-LATE&&q.available<t),180);
  return a&&b?{early:a,late:b,z:b.fields.map((x,i)=>x-a.fields[i])}:null;
}
function fixture(){
  const o=DAY;const q=Array.from({length:1440},(_,i)=>({mark:i*60,available:i*60,bid:100,ask:101}));
  const fixed=vector(q,o);
  const after=q.concat({mark:o,available:o,bid:400,ask:404});
  if(JSON.stringify(vector(after,o))!==JSON.stringify(fixed))throw Error('uses future');
  const later=q.map((x,i)=>i>=1435?{...x,bid:102+i-1435,ask:106+i-1435}:x);
  const diff=vector(later,o);
  if(JSON.stringify(diff.early)!==JSON.stringify(fixed.early)||diff.z.join()===fixed.z.join())throw Error('tail boundary fail');
  const missing=vector(q.filter((_,i)=>i!==1400),o);
  if(missing.late.pairCount!==fixed.late.pairCount-2)throw Error('counted transition across missing minute');
  if(vector(q.slice(0,1320),o)!==null)throw Error('ignored coverage gate');
  console.log('UTC, tail separation, future exclusion, missing minute and support guard passed');
}
if(typeof module!=='undefined')module.exports={vector};
fixture();