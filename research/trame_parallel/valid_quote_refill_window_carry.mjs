import fs from 'node:fs';
function rates(armed,refills,n){
 if(!armed||refills>armed+n)throw Error('counts');
 const lo=Math.max(0,refills-n)/armed;
 return {armed,refills_observed:refills,local_in_window:[lo,Math.min(armed,refills)/armed],
        unknown_after_window:[lo,Math.min(armed,refills+n)/armed]};
}
function audit(j){
 const out={};
 for(const [day,b] of Object.entries(j.diagnostics)){
  out[day]={};
  for(const [l,x] of Object.entries(b)){
   const a=x.totals_by_notice.armed,r=x.totals_by_notice.refill,n=x.windows;
   out[day][l]={bid:rates(a[0],r[0],n),ask:rates(a[1],r[1],n),
       both:rates(a[0]+a[1],r[0]+r[1],2*n)};
  }
 }
 const toy=rates(3,2,1);
 if(toy.local_in_window[0]!==1/3||toy.unknown_after_window[1]!==1)throw Error('incoming/outgoing');
 return out;
}
console.log(JSON.stringify(audit(JSON.parse(fs.readFileSync(process.argv[2],"utf8"))),null,2));