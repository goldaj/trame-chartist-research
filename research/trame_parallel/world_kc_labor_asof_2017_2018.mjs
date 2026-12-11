import {readFileSync} from 'node:fs';
const H=3600000,D=24*H;
const dt=new Intl.DateTimeFormat('en-CA',{timeZone:'America/Chicago',hourCycle:'h23',hour:'numeric',minute:'numeric'});
function gate(day){
 const b=Date.parse(day+'T00:00:00Z')+D;
 for(let h of [5,6])if(dt.format(b+h*H)==='00:00')return b+h*H;
 throw Error(day);
}
function monthEnd(x){let [y,m]=x.split('-').map(Number);return Date.UTC(y,m,1);}
export function audit(raw){
 const rows=raw.map(x=>({...x,a:gate(x.release),z:monthEnd(x.latest_observation)}));
 if(rows.length!==25||rows.some((x,i)=>x.a<=x.z||x.momentum===0||x.sha256.length!==64||(i&&rows[i-1].a>=x.a)))throw Error('version');
 const out={hours:{total:0,valid:0,early:0,signOpen:0},midnights:{total:0,valid:0,early:0,signOpen:0}};
 for(let t=Date.UTC(2017,0,1);t<Date.UTC(2019,0,1);t+=H){
  let a=rows.findLastIndex(r=>r.a<=t),b=rows.findLastIndex(r=>r.z<=t);let ok=a>=0&&t-rows[a].a<=45*D;
  for(let key of t%D===0?['hours','midnights']:['hours']){
   let p=out[key];p.total++;if(ok)p.valid++;
   if(a<b){p.early++;if(ok&&b>=0&&(Math.sign(rows[a].level)!==Math.sign(rows[b].level)||Math.sign(rows[a].momentum)!==Math.sign(rows[b].momentum)))p.signOpen++;}
  }
 }
 return {out,offsets:rows.reduce((a,x)=>(a[new Date(x.a).getUTCHours()]=(a[new Date(x.a).getUTCHours()]||0)+1,a),{}),minDelay:Math.min(...rows.slice(1).map(x=>(x.a-x.z)/H)),maxDelay:Math.max(...rows.slice(1).map(x=>(x.a-x.z)/H))};
}
if(process.argv[2])console.log(JSON.stringify(audit(JSON.parse(readFileSync(process.argv[2],'utf8'))),null,2));
