// node check.js -- intervalle semi-ouvert [ancienne date, publication attestée).
const a=Date.parse("2019-01-30T13:30:00Z"), b=Date.parse("2019-02-28T13:30:00Z");
const n=h=>Math.ceil(b/h)-Math.ceil(a/h);
console.log(JSON.stringify({hourly_origins:n(3600000),daily_origins:n(86400000),fit:false}));
