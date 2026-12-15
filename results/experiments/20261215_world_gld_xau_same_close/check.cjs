function run(raw,GLD,shas){
const H=[19,20,21], dates=new Map;
for(let m=6;m<=9;m++){
 const N=([7,8].includes(m)?31:30)*1440,t0=Date.UTC(2021,m-1,1);
 function read(s){let A=s.trim().split(/\r?\n/);if(!/^\d{13},/.test(A[0]))A.shift();
 if(A.length!==N)throw Error("rows");return A.map((r,j)=>{const a=r.split(",").map(Number),[t,o,h,l,c]=a;
 if(a.length!==5||a.some(x=>!Number.isFinite(x))||t!==t0+j*60000||!(l>0&&l<=Math.min(o,c)&&h>=Math.max(o,c)))throw Error("bad grid");
 return a;});}
 const [B,A]=[read(raw[2*(m-6)]),read(raw[2*(m-6)+1])];
 for(let j=0;j<N/1440;j++){
  const out=[];
  for(const h of H){
    const e=j*1440+60*h, a=A.slice(e-60,e), b=B.slice(e-60,e);
    const active=q=>Math.max(...q.map(x=>x[2]))>Math.min(...q.map(x=>x[3]));
    out.push({px:(A[e-1][4]+B[e-1][4])/2,active:active(a)&&active(b)});
  }
  dates.set(new Date(t0+j*86400000).toISOString().slice(0,10),out);
 }
}
const empty=()=>({n:0,agree:[0,0,0],flat:[0,0,0],gld_flat:0,near_flat_xau:[0,0,0]});
const R={all:empty(),nextCivilDay:empty(),weekendOrHoliday:empty()};
const days=GLD.filter(x=>x[0]>="2021-06-01"&&x[0]<="2021-09-30");
let missing=0, flatAnchor=[0,0,0], beforeSupport=0;
for(let i=1;i<days.length;i++){
 const [d,p]=days[i], [d0,p0]=days[i-1];
 if(d.slice(0,7)!==d0.slice(0,7))continue;
 beforeSupport++;
 const e=dates.get(d),s=dates.get(d0);if(!e||!s){missing++;continue;}
 for(let j=0;j<3;j++)flatAnchor[j]+=+(!e[j].active||!s[j].active);
 if([...e,...s].some(v=>!v.active))continue;
 const G=Math.sign(p-p0);
 for(const k of ["all",Date.parse(d)-Date.parse(d0)===86400000?"nextCivilDay":"weekendOrHoliday"]){
   const z=R[k];z.n++;z.gld_flat+=+(G===0);
   for(let j=0;j<3;j++){
    const q=Math.log(e[j].px/s[j].px);
    z.agree[j]+=+(G!==0&&G===Math.sign(q));z.flat[j]+=+(q===0);z.near_flat_xau[j]+=+(Math.abs(q)<.0001);
   }
 }
}
return {xau_source_shas:shas,clock_utc:H,glD_calendar_sessions:days.length,beforeSupport,missing,flatAnchor,results:R};
}
const fs=require('node:fs');const crypto=require('node:crypto');const [g,...files]=process.argv.slice(2);const data=files.map(p=>fs.readFileSync(p,'utf8'));const blob=s=>crypto.createHash('sha1').update('blob '+Buffer.byteLength(s)+'\0').update(s).digest('hex');console.log(JSON.stringify(run(data,JSON.parse(fs.readFileSync(g,'utf8')),data.map(blob)),null,2));
