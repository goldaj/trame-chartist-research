const fm=[
['2017-01-19',[409,334,321],[50,50,40],274],
['2017-01-26',[419,340,320],[40,40,40],274],
['2017-02-02',[419,341,323],[50,50,40],274]
];
const ffiec=[
['2017-01-19',[409,334,321],[50,50,40],274],
['2017-01-26',[419,340,320],[40,40,40],274],
['2017-02-02',[419,341,323],[50,50,40],274]
];
function audit(){return fm.map(([date,x,p,m],i)=>{const prev=fm[i-1];return {date,published_gate:null,archive_agrees:JSON.stringify(ffiec[i])===JSON.stringify(fm[i]),ratesBP:x,feesBP:p,marginBP:m,
  changeRates:prev?x.map((v,j)=>v-prev[1][j]):null,changeFees:prev?p.map((v,j)=>v-prev[2][j]):null};});}
console.log(JSON.stringify(audit(),null,2));
