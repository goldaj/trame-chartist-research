const e=[132.13,131.54,131.43,132.42,131.74];
const usd_eur=[1.1938,1.1905,1.1848,1.1857,1.1848],jpy_usd=[110.50,110.53,111.05,111.56,111.28];
const f=usd_eur.map((x,i)=>x*jpy_usd[i]);const log=x=>x.slice(1).map((v,i)=>1e4*Math.log(v/x[i]));
const a=log(e),b=log(f);
const token=r=>Math.abs(r)<=5?0:Math.sign(r);
const x={strict:a.filter((r,i)=>Math.sign(r)===Math.sign(b[i])).length,band:a.filter((r,i)=>token(r)===token(b[i])).length,changes:a.map((r,i)=>[Number(r.toFixed(2)),Number(b[i].toFixed(2)),token(r),token(b[i])])};
if(x.strict!==4||x.band!==3)throw Error('fixture');
x.source_lag_hours=[196.25,172.25,148.25,124.25,100.25];
console.log(JSON.stringify(x,null,2));
