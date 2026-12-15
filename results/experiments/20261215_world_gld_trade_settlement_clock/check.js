// Run with Node.js. Date-key illustration, not an actual GLD basket.
const D=86400000,trade=Date.parse('2021-08-27T00:00:00Z');
const uk=new Set(['2021-08-30']);
const day=d=>new Date(d).toISOString().slice(0,10);
function add(holidays){let t=trade,k=0;while(k<2){
 t+=D;const w=new Date(t).getUTCDay();
 if(w!==0&&w!==6&&!holidays.has(day(t)))k++;
}return t;}
const week=add(new Set()), london=add(uk);
const o={trade:day(trade),tPlusTwoCalendar:day(trade+2*D),weekdays:day(week),londonBankDays:day(london),gapDays:(london-trade)/D};
if(o.londonBankDays!=='2021-09-01'||o.gapDays!==5)throw Error('fixture');
console.log(JSON.stringify(o,null,2));
