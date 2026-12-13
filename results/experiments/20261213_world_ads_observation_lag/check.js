const claims=[
 ["03-19","03-14"],["03-26","03-21"],["04-02","03-28"],["04-09","04-04"],
 ["04-16","04-11"],["04-23","04-18"],["04-30","04-25"],["05-07","05-02"],
 ["05-14","05-09"],["05-21","05-16"],["05-28","05-23"],["06-04","05-30"],
 ["06-11","06-06"],["06-18","06-13"],["06-25","06-20"],["07-02","06-27"]
];
const date=x=>new Date("2020-"+x+"T00:00:00Z");
const lag=claims.map(([pub,ref])=>(date(pub)-date(ref))/86400000);
if (claims.length!==16 || lag.some(d=>d!==5) ||
    !claims.every(([pub,ref])=>date(pub).getUTCDay()===4 && date(ref).getUTCDay()===6))
  throw Error("annotation vérifiée attendue");
console.log({editions:claims.length,days:{min:Math.min(...lag),max:Math.max(...lag)}});
