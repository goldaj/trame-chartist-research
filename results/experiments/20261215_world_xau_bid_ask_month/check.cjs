function run(raws,shas){
function read(s){let A=s.trim().split(/\r?\n/);if(!/^\d{13},/.test(A[0]))A.shift();if(A.length!==43200)throw Error("rows");
return A.map((r,i)=>{const a=r.split(",").map(Number),[t,o,h,l,c]=a;if(a.length!==5||a.some(x=>!Number.isFinite(x))||t!==Date.UTC(2020,5,1)+i*60000||!(l>0&&l<=Math.min(o,c)&&h>=Math.max(o,c)))throw Error("invalid bar");return a;});}
const [bid,ask]=raws.map(read);const spreads=bid.map((a,i)=>Math.round((ask[i][4]-a[4])*1000)).sort((a,b)=>a-b);
const bars=[];const R={all:{n:0,flat_label:0,opposite:0,zero_mismatch:0},core:{n:0,flat_label:0,opposite:0,zero_mismatch:0}};let asym_flat=0;
for(let i=0;i<720;i++){
const a=[bid,ask].map(S=>{const x=S.slice(i*60,i*60+60);return {active:Math.max(...x.map(r=>r[2]))>Math.min(...x.map(r=>r[3])),close:x.at(-1)[4]};});
bars.push(a);asym_flat+=+(a[0].active!==a[1].active);
if(!i||[...a,...bars[i-1]].some(x=>!x.active))continue;
const time=new Date(bid[i*60][0]),d=time.getUTCDay(),h=time.getUTCHours();
const v=a.map((x,j)=>Math.sign(x.close-bars[i-1][j].close));
for(const k of ["all",...([0,6].includes(d)||h<6||h>=18?[]:["core"])]){
 let s=R[k];s.n++;s.flat_label+=+(v[0]===0&&v[1]===0);s.opposite+=+(v[0]*v[1]===-1);s.zero_mismatch+=+(v[0]!==v[1]&&(v[0]===0||v[1]===0));
}
}
return {source_shas:shas,minute_count:bid.length,spread_thousandths:{neg:spreads.filter(x=>x<0).length,zero:spreads.filter(x=>x===0).length,quantiles:[.05,.5,.95].map(x=>spreads[spreads.length*x|0])},hours_asymmetrically_flat:asym_flat,close_to_close:R};
}
const fs=require('node:fs');const crypto=require('node:crypto');const data=process.argv.slice(2).map(p=>fs.readFileSync(p,'utf8'));const ids=data.map(s=>crypto.createHash('sha1').update('blob '+Buffer.byteLength(s)+'\0').update(s).digest('hex'));console.log(JSON.stringify(run(data,ids),null,2));
