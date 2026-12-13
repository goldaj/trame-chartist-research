const swap=(pool,instrument,amount,outInstrument,outAmount)=>({pool,kind:"swap",instrument,amount,outInstrument,outAmount});
const transfer=(instrument,amount,to)=>({kind:"transfer",instrument,amount,to});
const w="WBTC",u="USDC";
const t=[transfer(w,40,"Pool1"),transfer(u,200,"Recipient")];
const validated=new Set(["Pool1","Pool2"]); // Fixture, NOT an address allowlist.
const legs=e=>{
 let sell=0,buy=0;
 for(const x of e)if(x.kind==="swap"&&validated.has(x.pool)&&x.amount>0&&x.outAmount>0){
   if(x.instrument===w&&x.outInstrument!==w)sell+=x.amount;
   if(x.outInstrument===w&&x.instrument!==w)buy+=x.outAmount;
 }
 return {sell,buy,net:sell-buy,sale_observed:sell>0};
};
const traces={
 custody_only:{seized:100,receiveAToken:false,logs:t},
 direct:{seized:100,receiveAToken:false,logs:[...t,swap("Pool1",w,40,u,200)]},
 buy_only:{seized:100,receiveAToken:false,logs:[swap("Pool1",u,200,w,40)]},
 pooled_roundtrip:{seized:100,receiveAToken:false,logs:[swap("Pool1",u,200,w,40),swap("Pool2",w,40,u,210)]},
 atoken:{seized:100,receiveAToken:true,logs:[transfer("aWBTC",100,"Recipient")]}
};
if(JSON.stringify(traces.custody_only.logs)!==JSON.stringify(traces.direct.logs.filter(x=>x.kind!=="swap")))throw Error("fixture");
const result=Object.fromEntries(Object.entries(traces).map(([k,v])=>[k,{...legs(v.logs),seized:v.seized,receiveAToken:v.receiveAToken}]));
if(result.direct.sell!==40||result.custody_only.sale_observed||result.pooled_roundtrip.net!==0||result.atoken.sale_observed)throw Error("bad classification");
console.log(JSON.stringify(result,null,2));
