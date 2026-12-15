// Node.js. Data transcribed from the four original ISM releases.
const data=[
 ["Oct","industry",60.8,75.6,5,"2021-11-01T14:00:00Z"],
 ["Oct","services",66.7,75.7,4,"2021-11-03T14:00:00Z"],
 ["Nov","industry",61.1,72.2,5,"2021-12-01T15:00:00Z"],
 ["Nov","services",69.1,75.7,4,"2021-12-03T15:00:00Z"]];
const r=(x)=>Math.round(x*1000)/1000;
const result=data.map(([m,sector,pmi,deliver,k,t])=>({m,sector,pmi,deliver,t,
  addedFromAboveNeutral:r((deliver-50)/k),neutralDeliveryPMI:r(pmi-(deliver-50)/k)}));
const gaps=[1,3].map(i=>(Date.parse(data[i][5])-Date.parse(data[i-1][5]))/3600000);
if(gaps.some(g=>g!==48))throw Error('fixture');
console.log(JSON.stringify({gaps,result},null,2));
