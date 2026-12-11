const rows=[
[2016,[12303,12376.4,12468.5,12541.2],[12271.7,12338,12400.8,12499.9],[12292,12358.6,12409.3,12458.8]],
[2017,[13222.6,13267.8,13306.8,13421.6],[13152.1,13205.7,13259.6,13350.8],[13168.9,13231.3,13279.4,13315.9]]];
const pct=(a,b)=>a.map((x,i)=>100*(b[i]/x-1));
const audit=()=>rows.map(([year,old,reissued,fresh])=>{const same=pct(reissued,fresh),naive=pct(old,fresh);return {year,same,naive,revision:pct(old,reissued),signFlips:same.map((x,i)=>Math.sign(x)!==Math.sign(naive[i]))}});

console.log(JSON.stringify(audit(),null,2));
