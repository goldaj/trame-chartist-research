function run(raw,shas){
const base=Date.UTC(2021,7,1),N=31*1440,cut=Date.UTC(2021,7,26,6);
function read(s,n,step,gap){let v=s.trim().split(/\r?\n/);if(!/^\d{13},/.test(v[0]))v.shift();
if(!gap&&v.length!==n)throw Error("rows");
let out=Array(n).fill(null),last=-1;
for(const r of v){const a=r.split(",").slice(0,5).map(Number),[t,o,h,l,c]=a,j=(t-base)/step;
if(!a.every(Number.isFinite)||!Number.isInteger(j)||j<0||j>=n||j<=last||l<=0||l>Math.min(o,c)||h<Math.max(o,c))throw Error("bad grid");
out[j]=a;last=j;}
return out;}
const coin=read(raw[0],N/60,3600000,true),bid=read(raw[1],N,60000),ask=read(raw[2],N,60000);
const gold=[];
for(let i=0;i<coin.length;i++){
 const j=60*i, b=bid.slice(j,j+60),a=ask.slice(j,j+60);
 const active=q=>Math.max(...q.map(r=>r[2]))>Math.min(...q.map(r=>r[3]));
 gold.push({px:(b.at(-1)[4]+a.at(-1)[4])/2,active:active(b)&&active(a)});
}
const nullrow=()=>({n:0,opposite:0,zero_coin:0,zero_gold:0,gold_under_1:0,zero_coin_at_small_gold:0,excluded_missing_pair:0});
const out={before:nullrow(),after:nullrow(),balanced_before:nullrow()};
for(let i=1;i<coin.length;i++){
 const t=new Date(base+i*3600000),d=t.getUTCDay(),h=t.getUTCHours();
 if(d===0||d===6||h<6||h>=18||!gold[i].active||!gold[i-1].active||+t===cut)continue;
 const since=+t>cut,groups=since?["after"]:["before",...(+t>=Date.UTC(2021,7,19,6)?["balanced_before"]:[])];
 if(!coin[i]||!coin[i-1]){for(const g of groups)out[g].excluded_missing_pair++;continue;}
 const x=coin[i][4]-coin[i-1][4],z=gold[i].px-gold[i-1].px;
 for(const G of groups){const q=out[G];q.n++;q.opposite+=+(Math.sign(x)*Math.sign(z)===-1);q.zero_coin+=+(x===0&&z!==0);q.zero_gold+=+(z===0);q.gold_under_1+=+(Math.abs(z)<1);q.zero_coin_at_small_gold+=+(x===0&&z!==0&&Math.abs(z)<1);}
}
return {source_shas:shas,conditions:out,coin_missing:coin.flatMap((v,i)=>v?[]:[new Date(base+i*3600000).toISOString()])};
}
const fs=require('node:fs');const crypto=require('node:crypto');const cp=require('node:child_process');const [p,b,a]=process.argv.slice(2);const z=fs.readFileSync(p);const ask=fs.readFileSync(a,'utf8'),bid=fs.readFileSync(b,'utf8');const blob=s=>crypto.createHash('sha1').update('blob '+Buffer.byteLength(s)+'\0').update(s).digest('hex');console.log(JSON.stringify(run([cp.execFileSync('unzip',['-p',p],{encoding:'utf8'}),bid,ask],[crypto.createHash('sha256').update(z).digest('hex'),blob(bid),blob(ask)]),null,2));
