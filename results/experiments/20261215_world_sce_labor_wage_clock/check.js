// Run with Node.js. Public source: https://www.newyorkfed.org/newsevents/news/research/2021/20210907
const prev={reservation:64226,received:62911,expected:54646};
const curr={reservation:68954,received:58469,expected:57207};
const marchReservation=71403;
const delta=(a,b)=>100*(a/b-1);
const nominal=Date.parse('2021-08-01T00:00:00Z');
const notBefore=Date.parse('2021-09-07T04:00:00Z');
const conservative=Date.parse('2021-09-08T04:00:00Z');
const out={
  reservation_yoy_pct:delta(curr.reservation,prev.reservation),
  reservation_since_march_pct:delta(curr.reservation,marchReservation),
  expected_yoy_pct:delta(curr.expected,prev.expected),
  received_yoy_pct:delta(curr.received,prev.received),
  reservation_to_received:[prev.reservation/prev.received,curr.reservation/curr.received],
  reservation_to_expected:[prev.reservation/prev.expected,curr.reservation/curr.expected],
  early_H1_minimum:(notBefore-nominal)/3600000,early_H1_conservative:(conservative-nominal)/3600000,
  early_D1_conservative:Math.ceil((conservative-nominal)/86400000),
};
if(out.early_H1_conservative!==916 || Math.sign(out.expected_yoy_pct)===Math.sign(out.received_yoy_pct))throw Error('fixture');
console.log(JSON.stringify(out,null,2));
