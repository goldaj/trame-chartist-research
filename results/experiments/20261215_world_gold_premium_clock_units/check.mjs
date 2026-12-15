// node check.mjs
export function spread(shanghaiCnyPerGram,cnyPerUsd,londonUsdPerOz) {
 if (![shanghaiCnyPerGram,cnyPerUsd,londonUsdPerOz].every(x=>Number.isFinite(x)&&x>0))throw Error("missing leg");
 return shanghaiCnyPerGram/cnyPerUsd*31.1034768-londonUsdPerOz;
}
const sh=7*60;
const out=[0,60].map(london=>({
 shanghai_to_london_auction_min:630-london-sh,
 shanghai_to_lbma_public_midnight_scenario_min:1440-london-sh,
 ny_noon_minus_shanghai_min:[16,17].map(h=>60*h-sh)
}));
if(Math.abs(spread(400,7,1750)-27.3415314285715)>1e-10)throw Error("fixture");
console.log(JSON.stringify(out));
