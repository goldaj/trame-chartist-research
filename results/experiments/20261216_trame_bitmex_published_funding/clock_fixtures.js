// Synthetic-only. Times are seconds, with a pre-2022 cutoff.
const end=1640995200;
function feature(event, origin, instrument, field) {
 if(!Number.isInteger(origin)||origin>=end)throw Error('reserve origin');
 if(!event||event.symbol!==instrument||!['settled','locked','indicative'].includes(field))return null;
 const {settle, published, verified, t, rate}=event;
 if(!Number.isInteger(settle)||settle>=end||!Number.isFinite(rate))return null;
 if(field==='settled')return settle<origin&&event.kind==='settled'?rate:null;
 if(!verified||!Number.isInteger(published)||published>=origin||published>=settle)return null;
 if(field==='locked')return event.kind==='locked'&&origin<settle?rate:null;
 return event.kind==='indicative'&&Number.isInteger(t)&&t<=published&&origin<settle?rate:null;
}
const o=1609459200, base={symbol:'XBTUSD',settle:o+1,rate:2};
const cases=[
 [base,'settled',null],
 [{...base,settle:o-1,kind:'settled'},'settled',2],
 [{...base,settle:o,kind:'settled'},'settled',null],
 [{...base,verified:true,published:o-1,kind:'locked'},'locked',2],
 [{...base,verified:false,published:o-1,kind:'locked'},'locked',null],
 [{...base,verified:true,published:o-1,kind:'indicative',t:o-2},'locked',null],
 [{...base,verified:true,published:o-1,kind:'indicative',t:o-2},'indicative',2],
 [{...base,verified:true,published:o,kind:'locked'},'locked',null],
 [{...base,symbol:'ETHUSD',verified:true,published:o-1,kind:'locked'},'locked',null],
 [{...base,settle:end,verified:true,published:o-1,kind:'locked'},'locked',null]
];
for(const [e,k,expected] of cases)if(feature(e,o,'XBTUSD',k)!==expected)throw Error(k);
console.log('10 synthetic funding clock fixtures passed');
