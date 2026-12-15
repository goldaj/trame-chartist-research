function run(raw,shas){
const start=Date.UTC(2021,7,1),N=31*1440,cut=Date.UTC(2021,7,26,6);
function read(s){let v=s.trim().split(/\r?\n/);if(!/^\d{13},/.test(v[0]))v.shift();
if(v.length!==N)throw Error("rows");
return v.map((r,j)=>{const a=r.split(",").slice(0,5).map(Number),[t,o,h,l,c]=a;
if(!a.every(Number.isFinite)||t!==start+j*60000||l<=0||l>Math.min(o,c)||h<Math.max(o,c))throw Error("bad grid");
return a;});}
const [bid,ask]=raw.map(read),gold=[],missing=new Set([2,3,4,5].map(h=>Date.UTC(2021,7,13,h)));
for(let i=0;i<N/60;i++){
 const j=60*i, b=bid.slice(j,j+60),a=ask.slice(j,j+60);
 const active=q=>Math.max(...q.map(r=>r[2]))>Math.min(...q.map(r=>r[3]));
 gold.push({px:(b.at(-1)[4]+a.at(-1)[4])/2,active:active(b)&&active(a)});
}
const G={pre:[],recentPre:[],post:[]};
for(let i=1;i<gold.length;i++){
 const t=new Date(start+i*3600000),d=t.getUTCDay(),h=t.getUTCHours();
 if(d===0||d===6||h<6||h>=18||!gold[i].active||!gold[i-1].active||+t===cut||missing.has(+t)||missing.has(+t-3600000))continue;
 const row=[gold[i-1].px,gold[i].px];
 if(+t>cut)G.post.push(row);else{
 G.pre.push(row);if(+t>=Date.UTC(2021,7,19,6))G.recentPre.push(row);}
}
const results={};
for(const [k,L] of Object.entries(G)){
 function measure(step){
  const n=[];
  for(let i=0;i<100;i++){
   const off=i/100*step;
   const q=x=>Math.round((x-off)/step);
   let count=0;
   for(const [a,b] of L){
    const base=Math.sign(b-a), after=Math.sign(q(b)-q(a));
    if(base*after<0)throw Error("monotonicity");
    count+=+(base!==0&&after===0);
   }n.push(count);
  }
  n.sort((a,b)=>a-b);
  return {min:n[0],median:(n[49]+n[50])/2,max:n.at(-1)};
 }
 results[k]={n:L.length,dollar:measure(1),cent:measure(.01),gold_move_gte_one:L.filter(([a,b])=>Math.abs(a-b)>=1).length};
}
return {source_shas:shas,results};
}
const fs=require('node:fs');const crypto=require('node:crypto');const data=process.argv.slice(2).map(p=>fs.readFileSync(p,'utf8'));const blob=s=>crypto.createHash('sha1').update('blob '+Buffer.byteLength(s)+'\0').update(s).digest('hex');console.log(JSON.stringify(run(data,data.map(blob)),null,2));
