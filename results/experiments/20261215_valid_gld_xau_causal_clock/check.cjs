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

const days=GLD.filter(x=>x[0]>="2021-06-01"&&x[0]<="2021-09-30"), pairs=[];
for(let i=2;i<days.length;i++){
 const [d,p]=days[i], [d1,p1]=days[i-1],[d0,p0]=days[i-2];
 if(d.slice(0,7)!==d0.slice(0,7))continue;
 const a=dates.get(d0),b=dates.get(d1),c=dates.get(d);
 if(!a||!b||!c||[...a,...b,...c].some(v=>!v.active))continue;
 const y=Math.sign(p-p1);
 pairs.push({d,y,signs:{
  persistence:Math.sign(p1-p0),
  prior19:Math.sign(b[0].px-a[0].px),prior20:Math.sign(b[1].px-a[1].px),delayed21:Math.sign(b[2].px-a[2].px),
  forbidden_future20:Math.sign(c[1].px-b[1].px),forbidden_future19:Math.sign(c[0].px-b[1].px)
 }});
}
const out={};const w=[pairs.filter(r=>r.y<0).length,pairs.filter(r=>r.y>0).length];
for(const k of Object.keys(pairs[0].signs)){
 const a=pairs.filter(r=>r.y!==0&&r.y===r.signs[k]);
 const v=[a.filter(r=>r.y<0).length,a.filter(r=>r.y>0).length];
 out[k]={hits:a.length,flats:pairs.filter(r=>r.signs[k]===0).length,ba:.5*(v[0]/w[0]+v[1]/w[1])};
}
return {xau_source_shas:shas,n:pairs.length,up:w[1],down:w[0],out};
}
const fs=require('node:fs');const crypto=require('node:crypto');const [g,...files]=process.argv.slice(2);const data=files.map(p=>fs.readFileSync(p,'utf8'));const blob=s=>crypto.createHash('sha1').update('blob '+Buffer.byteLength(s)+'\0').update(s).digest('hex');console.log(JSON.stringify(run(data,JSON.parse(fs.readFileSync(g,'utf8')),data.map(blob)),null,2));
