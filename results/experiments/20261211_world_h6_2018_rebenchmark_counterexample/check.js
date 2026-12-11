const old=[13802.2,13850.7,13858.3,13962.5], reissued=[13797.0,13831.9,13820.7,13932.4], fresh=[13804.3,13830.1,13841.6,13888.8];
const pct=(a,b)=>a.map((x,i)=>100*(b[i]/x-1));
const audit=()=>{const same=pct(reissued,fresh),naive=pct(old,fresh);return {same,naive,revision:pct(old,reissued),signFlips:same.map((x,i)=>Math.sign(x)!==Math.sign(naive[i]))}};

console.log(JSON.stringify(audit(),null,2));
