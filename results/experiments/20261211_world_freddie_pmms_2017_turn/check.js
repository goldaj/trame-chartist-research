const rows=[['2016-12-29',432,355,330,5],['2017-01-05',420,344,333,4],['2017-01-12',412,337,323,5]];
const witnesses=[[432,355,330],[420,344,333]];
function audit(){return rows.map(([d,x,y,z,f],i)=>{const prev=rows[i-1];const gate=new Date(Date.parse(d)+30*3600000).toISOString();
return {d,x,y,z,variable_fee_bp:f*10,gate,train_by_gate:gate<'2017-01-01',delta_fixed:prev?x-prev[1]:null,delta_ARM:prev?z-prev[3]:null,delta_ARM_fee:prev?10*(f-prev[4]):null,agree_with_previous_report:prev?JSON.stringify(prev.slice(1,4))===JSON.stringify(witnesses[i-1]):null};});}
console.log(JSON.stringify(audit(),null,2));
