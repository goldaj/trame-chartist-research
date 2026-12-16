const s={opening_koz:40796,creates_koz:6325.9,redeems_koz:15146.2,other_sales_koz:145.3,shares_created:67500000,shares_redeemed:161600000};
const net=s.creates_koz-s.redeems_koz,close=s.opening_koz+net-s.other_sales_koz;
const out={...s,net_shares:s.shares_created-s.shares_redeemed,net_baskets:(s.shares_created-s.shares_redeemed)/100000,net_ap_koz:net,closing_koz:close,fee_sales_fraction_of_decrease_pct:100*s.other_sales_koz/(s.opening_koz-close)};
if(Math.abs(close-31830.4)>1e-8||out.net_baskets!==-941)throw Error("reconcile");
console.log(JSON.stringify(out,null,2));
