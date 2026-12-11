const days=[8,15,22,29], rows=[
  [[13118.1,13206.0,13261.1,13250.1],[13136.1,13224.5,13258.1,13221.7]],
  [[13136.1,13224.5,13258.2,13221.8],[13152.8,13241.5,13231.8,13298.3]],
  [[13152.8,13241.5,13231.8,13298.3],[13166.9,13246.4,13234.1,13321.5]],
  [[13167.0,13246.5,13234.4,13321.7],[13181.0,13240.1,13235.7,13344.8]]];
function audit(){
const H=3600000;
return days.map((d,i)=>{
 const date=Date.UTC(2016,11,d),p=date+21.5*H,h=Math.ceil(p/H)*H,old=date+29*H;
 return {release:new Date(p).toISOString(),first_full_hour:new Date(h).toISOString(),conservative_date_only:new Date(old).toISOString(),hours_between_gates:(old-h)/H,by_horizon_pct:rows[i][1].map((x,j)=>100*(x/rows[i][0][j]-1))};
});
}
console.log(JSON.stringify(audit(),null,2));
