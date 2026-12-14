import {readFileSync} from "node:fs";
const m=JSON.parse(readFileSync(process.argv[2],"utf8"));
const need=.60-m.base,avail=m.parts.union.weight;
const rows=[.5,.65,.75,.80,.90,1].map(retained=>{
  const repair=avail*retained,harm=repair-need;
  return {retained,repair,max_harm:harm>=0?harm:null,short_of_target:harm<0?-harm:0,precision_at_limit:harm>=0?repair/(repair+harm):null};
});
console.log(JSON.stringify({need,avail,retention_if_zero_harm:need/avail,retention_price_if_zero_harm:need/(avail-m.parts.flow_only.weight),rows},null,2));
