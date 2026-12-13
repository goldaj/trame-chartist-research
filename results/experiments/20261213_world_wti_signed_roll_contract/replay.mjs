const may=[18.27,-37.63,10.01], june=[25.03,20.43,11.57];
const measure=a=>a.slice(1).map((v,i)=>({signed_move:v-a[i],
  simple_pct:100*(v-a[i])/a[i],scaled_by_apr17_pct:100*(v-a[i])/a[0],
  log_change:v>0&&a[i]>0?Math.log(v/a[i]):null,zero_cross:Math.sign(v)!==Math.sign(a[i])}));
const res={may:measure(may),june:measure(june),spread_june_minus_may:may.map((x,i)=>june[i]-x)};
if(res.may[1].signed_move<=0||res.may[1].simple_pct>=0||res.june[1].signed_move>=0)throw Error("contrast");
console.log(JSON.stringify(res,null,2));
