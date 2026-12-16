const Y={start:388100000,end:600950000,c:398700000,r:185850000};
const Q={start:600950000,end:619300000,c:176700000,r:158350000};
const jan=647700000;
function a({start,end,c,r}){
 if(start+c-r!==end)throw Error("reconciliation");
 return {net:c-r,gross:c+r,net_pct:start?100*(c-r)/start:null,cancelled_pct:100*(1-Math.abs(c-r)/(c+r)),gross_baskets:(c+r)/50000};
}
console.log(JSON.stringify({year2020:a(Y),q1_2021:a(Q),jan_move_pct:100*(jan/Q.start-1),jan_to_march_pct:100*(Q.end/jan-1)},null,2));
