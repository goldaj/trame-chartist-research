function group(quotes,t,guard){
  if(!Number.isSafeInteger(t)||!Number.isSafeInteger(guard)||guard<0)throw Error('clock');
  const settled=quotes.filter(q=>q.available<t-guard).slice(-31);
  if(settled.length!==31)return null;
  let sided=[0,0,0,0], middle=[0,0,0,0];
  const last=settled.at(-1);
  if(last.mark>last.available||t-last.mark>180+guard)return null;
  for(let i=0;i<settled.length;i++){
    const x=settled[i];
    if(!Number.isFinite(x.bid)||!Number.isFinite(x.ask)||x.bid<=0||x.bid>x.ask||x.mark>x.available)return null;
    if(i===0)continue;
    const prev=settled[i-1];
    if(x.mark-prev.mark!==60||x.available<prev.available)return null;
    const b=Math.sign(x.bid-prev.bid),a=Math.sign(x.ask-prev.ask);
    if(b&&!a)sided[0]+=b;else if(a&&!b)sided[1]+=a;
    else if(a&&b&&b===a)sided[2]+=b;else if(a&&b)sided[3]+=a;
    const dm=Math.sign((x.bid+x.ask)-(prev.bid+prev.ask));
    const dw=Math.sign((x.ask-x.bid)-(prev.ask-prev.bid));
    middle[0]+=dm;middle[1]+=dw;
    if(dm&&dw){middle[2]+=dm;middle[3]+=dw}
  }
  return {sided:sided.map(x=>x/30),middle:middle.map(x=>x/30)};
}
function fixture(){
  const q=(mark,bid,ask)=>({mark,available:mark,bid,ask});
  const base=Array.from({length:31},(_,i)=>q(i*60+60,1,2));
  base[30]=q(1860,1,3);
  const two=base.map(x=>({...x}));two[30]=q(1860,2,4);
  const x=group(base,1920,0), y=group(two,1920,0);
  if(!x||!y||x.middle.join()!==y.middle.join()||x.sided.join()===y.sided.join())throw Error('side witness');
  const withFuture=base.concat(q(1920,10,12),q(1980,12,16));
  if(JSON.stringify(group(withFuture,1920,0))!==JSON.stringify(x))throw Error('future');
  if(group(base.filter((_,i)=>i!==12),1920,0)!==null)throw Error('gap');
  if(group(base,1920,60)!==null)throw Error('inclusive cutoff');
  if(group(base.map((v,i)=>i===14?{...v,ask:0}:v),1920,0)!==null)throw Error('crossed quote');
  const noFreq=base.map((v,i)=>i===14?{...v,mark:v.mark+1}:v);
  if(group(noFreq,1920,0)!==null)throw Error('invalid market grid');
  console.log('side vs middle, future mutation, equality cutoff, gap, crossed and irregular checks passed',x,y);
}
if(typeof module!=='undefined')module.exports={group};
fixture();