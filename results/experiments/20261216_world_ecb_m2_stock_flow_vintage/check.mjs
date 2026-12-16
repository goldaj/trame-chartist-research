const data={oct_first:{m2_stock:14540,m2_flow:84,m2_yoy_pct:7.5,release:"2021-11-26"},nov_first:{m2_stock:14585,m2_flow:42,m2_yoy_pct:7.0,m3_flow:52,m3_yoy_pct:7.3,release:"2021-12-29"},nov_restated_in_dec:{m2_flow:51,m2_yoy_pct:7.1,m3_yoy_pct:7.4,release:"2022-01-28"}};
const naive=data.nov_first.m2_stock-data.oct_first.m2_stock;
const revision=data.nov_restated_in_dec.m2_flow-data.nov_first.m2_flow;
const result={stock_difference_across_vintages:naive,flow_first_print:data.nov_first.m2_flow,flow_revision:revision,flow_revision_relative_pct:100*revision/data.nov_first.m2_flow,yoy_revision_bp:Math.round((data.nov_restated_in_dec.m2_yoy_pct-data.nov_first.m2_yoy_pct)*100),data};
if(naive===result.flow_first_print||data.nov_restated_in_dec.release<"2022-01-01")throw Error("vintage");
console.log(JSON.stringify(result,null,2));
