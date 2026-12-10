function audit(m){const rows=m.rows.map(r=>({...r,t:Date.parse(r.availableUtc)}));if(rows.length!==36)throw Error("rows");const H=3600000,DAY=24*H;const bounds=[[Date.parse("2013-01-01"),Date.parse("2017-01-01")],[Date.parse("2017-01-01"),Date.parse("2022-01-01")]];
const a={};for(const [i,[lo,hi]] of bounds.entries())for(const [name,step] of [["H1",H],["D1",DAY]]){
const res={start:new Date(lo).toISOString(),endExclusive:new Date(hi).toISOString(),live:0,inFirst24h:0,signAvailable:0,laggedSignDifference:0,both:0,pulseBySign:{"-1":0,"0":0,"1":0}};
let j=-1;for(let t=lo;t<hi;t+=step){while(j+1<rows.length&&rows[j+1].t<=t)j++;if(j<0||t-rows[j].t>=120*DAY)continue;const s=Math.sign(rows[j].growth);res.live++;res.signAvailable+=s!==0;if(t-rows[j].t<DAY){res.inFirst24h++;res.pulseBySign[s]++;}if(j>0){res.both++;res.laggedSignDifference+=s!==Math.sign(rows[j-1].growth);}}
a[(i===0?"TRAIN":"MONITOR")+"-"+name]=res;
}return a;}
if(typeof process!=="undefined"){const f=require("fs");console.log(JSON.stringify(audit(JSON.parse(f.readFileSync(process.argv[2],"utf8"))),null,2));}
