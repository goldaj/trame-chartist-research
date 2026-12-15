function check(s){
const rows=s.trim().split(/\r?\n/);const start=Date.UTC(2020,5,1), hours=[];
let bad=0;
for(let i=0;i<rows.length;i++){
 const a=rows[i].split(",").map(Number); const [t,o,h,l,c]=a; 
 if(a.length!==5||a.some(x=>!Number.isFinite(x))||t!==start+60000*i||l<=0||l>Math.min(o,c)||h<Math.max(o,c)){bad++;continue;}
 const j=i/60|0; let v=hours[j]??={lo:l,hi:h,n:0};v.lo=Math.min(v.lo,l);v.hi=Math.max(v.hi,h);v.n++;
}
const m={rows:rows.length,bad,start:new Date(start).toISOString(),end:new Date(start+60000*(rows.length-1)).toISOString(),all:{total:0,flat:0},weekday06to18:{total:0,flat:0},weekend:{total:0,flat:0}};
for(let j=0;j<hours.length;j++){
 const x=hours[j];if(x?.n!==60)continue;
 const date=new Date(start+j*3600000), w=[0,6].includes(date.getUTCDay());
 for(const key of ["all",...(w?["weekend"]:date.getUTCHours()>=6&&date.getUTCHours()<18?["weekday06to18"]:[])]){
  m[key].total++; m[key].flat+=+(x.lo===x.hi);
 }
}
return m;
}
const fs=require('node:fs');const raw=fs.readFileSync(process.argv[2],'utf8');console.log(JSON.stringify(check(!/^\d{13},/.test(raw)?raw.split('\n').slice(1).join('\n'):raw),null,2));
