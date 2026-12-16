const ounce=32.15, tick=.05;
const f=(yuanPerGram,cnhPerUsd)=>Math.round((yuanPerGram*1000/(cnhPerUsd*ounce))/tick)*tick;
const assert=x=>{if(!x)throw Error("fixture")};
function check(){
const start=14*60+15, fx=15*60,t0=8*60;
const rows=[7,7.2].map(rate=>({fictional_pm:400,fictional_fx:rate,fictional_sgu:f(400,rate).toFixed(2)}));
assert(f(400,7.2)<f(400,7)); assert(f(400,7)===f(400,7)); 
return {beijing_start_pm_utc_min:start-t0,beijing_fx_utc_min:fx-t0,clock_difference_min:fx-start,rows};
}
console.log(JSON.stringify(check(),null,2));
