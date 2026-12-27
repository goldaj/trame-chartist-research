function run(raw){
function check(x,msg){if(!x)throw Error(msg)}
let hash=0xcbf29ce484222325n;for(let i=0;i<raw.length;i++)hash=((hash^BigInt(raw.charCodeAt(i)))*0x100000001b3n)&0xffffffffffffffffn;check(hash.toString(16)==="8bc16902c74ab2e0","hash");
let rows=raw.trimEnd().split("\n").slice(1).map(l=>{let a=l.split(",");return {ts:Date.parse(a[0].replace(" ","T")),c:Number(a[4])}});check(rows.length===3653,"n");check(rows[0].ts===Date.UTC(2012,0,1)&&rows.at(-1).ts===Date.UTC(2021,11,31),"dates");check(rows.every((r,i)=>r.c>0&&Number.isFinite(r.c)&&(!i||r.ts-rows[i-1].ts===86400000)),"grid");
const cat=n=>n===0?0:n<=2?1:n<=6?2:3, gap=n=>n<=2?0:n<=6?1:2;
function events(c){let last=-1,prev=-1,sign=0;return c.map((v,t)=>{if(t<7)return null;let h=c.slice(t-7,t);if(v>Math.max(...h)||v<Math.min(...h)){prev=last;last=t;sign=+(v>Math.max(...h));}return prev<0?null:[sign,cat(t-last),gap(last-prev)];})}
const eps=1e-12;
function areaFeatures(c,t){let r=[];for(let j=t-7;j<=t;j++)r.push(Math.log(c[j]/c[j-1]));let sum=r.reduce((a,b)=>a+b,0),last=+(c[t]>c[t-1]),end=last*2+(sum>eps?1:0),abs=r.map(Math.abs),total=abs.reduce((a,b)=>a+b,0);
function shape(z){let area=0,cs=0,prev=0,cross=0;for(let i=0;i<7;i++){cs+=z[i];let d=cs-sum*(i+1)/8;area+=d;let s=d>eps?1:d< -eps?-1:0;if(s){if(prev&&s!==prev)cross++;prev=s}}return [+(area>eps),Math.min(2,cross)]}
let [ar,cross]=shape(r),[rev]=shape(r.slice().reverse());return [last,end,end*2+ar,end*3+cross,end*2+(total>eps&&Math.max(...abs)/total>=1/3?1:0),end*2+rev];
}
const dims=[2,4,8],end=(t,d,phase)=>t-((t-phase)%d+d)%d;
function dyFeatures(c,t){let last=+(c[t]>c[t-1]),roll=last,closed=last,shift=last;for(let d of dims){let e=end(t,d,0),s=end(t,d,d/2);roll=2*roll+ +(c[t]>c[t-d]);closed=2*closed+ +(c[e]>c[e-d]);shift=2*shift+ +(c[s]>c[s-d]);}let e=end(t,8,0),age=t-e,cat=age<=1?0:age<=3?1:2;return [last,roll,closed,shift,3*closed+cat,2*closed+ +(c[t]>c[e])]}
const c=rows.map(r=>r.c), ev=events(c),data=[];
function regime(t){let rr=[];for(let j=t-29;j<=t;j++)rr.push(Math.log(c[j]/c[j-1]));let prod=0;for(let j=1;j<rr.length;j++)prod+=Math.sign(rr[j])*Math.sign(rr[j-1]);let v=rr.map(Math.abs).sort((a,b)=>a-b),med=(v[14]+v[15])/2;return 4*+(prod>0)+2*+(Math.abs(rr.at(-1))>=med)+ +(c[t]>c[t-30])}
for(let t=60;t<c.length-1;t++){if(!ev[t]||!ev[t-7])continue;let last=+(c[t]>c[t-1]),[s,age]=ev[t],a=areaFeatures(c,t),dy=dyFeatures(c,t);data.push({d:rows[t+1].ts,y:+(c[t+1]>c[t]),f:[last,(last*2+s)*4+age,a[2],dy[2],a[1]],reg:regime(t),lag:regime(t-30)})}
function experts(start,stop){let tr=data.filter(r=>r.d<start),te=data.filter(r=>r.d>=start&&r.d<stop);check(tr.at(-1).d<te[0].d,"split");let prior=tr.reduce((s,r)=>s+r.y,0)/tr.length;let maps=Array.from({length:5},(_,j)=>{let cells=new Map();for(let r of tr){let k=r.f[j],a=cells.get(k)||[0,0];a[0]++;a[1]+=r.y;cells.set(k,a)}return cells});
return te.map(r=>{let p=[0,1,2,3].map(j=>{let a=maps[j].get(r.f[j]);if(!a||a[0]<20){if(j===2)a=maps[4].get(r.f[4]);if(j!==2||!a||a[0]<20)a=maps[0].get(r.f[0])}return a&&a[0]>=20?(a[1]+1)/(a[0]+2):prior});let q=p.map(v=>v*(1-prior)/(v*(1-prior)+(1-v)*prior));check(q.every((v,j)=>(v>.5)===(p[j]>prior)),"threshold");return {...r,p,q}})}
let oof=[];for(let y=2015;y<=2019;y++)oof.push(...experts(Date.UTC(y,0,1),Date.UTC(y+1,0,1)));let te=experts(Date.UTC(2020,0,1),Date.UTC(2022,0,1));check(oof.length===1826&&te.length===731&&oof.at(-1).d<te[0].d,"split");
const loss=r=>r.p.map(p=>-Math.log(r.y?p:1-p)),sum=[0,0,0,0];for(let r of oof)loss(r).forEach((v,j)=>sum[j]+=v);
let best=sum.indexOf(Math.min(...sum)),names=["LAST","AGE","AREA","CLOSED","EQUAL","BEST-LL","BMA-FULL","BMA-TEMP","ONLINE-FULL","ONLINE-TEMP"],pred=names.map(()=>[]),eff=names.map(()=>[]);function weight(l){let m=Math.min(...l),w=l.map(x=>Math.exp(m-x)),z=w.reduce((s,v)=>s+v,0);return w.map(v=>v/z)}
let one=j=>Array.from({length:4},(_,k)=>+(j===k));let equal=[.25,.25,.25,.25],full=weight(sum),temp=weight(sum.map(v=>30*v/oof.length)),on=sum.slice(),ot=sum.map(v=>90*v/oof.length),n=90,d=Math.pow(2,-1/90);
function pre(){return [0,1,2,3].map(one).concat([equal,one(best),full,temp,weight(on),weight(ot.map(v=>30*v/n))])}
for(let r of te){let w=pre();for(let j=0;j<w.length;j++){let v=w[j].reduce((s,z,k)=>s+z*r.q[k],0);pred[j].push(v);eff[j].push(1/w[j].reduce((s,z)=>s+z*z,0))}let before=JSON.stringify(w);check(before===JSON.stringify(pre()),"before");let l=loss(r);for(let j=0;j<4;j++){on[j]+=l[j];ot[j]=d*ot[j]+l[j]}n=d*n+1}
let hard=pred.map(a=>a.map(v=>+(v>.5)));function met(p,j,indices){let n=[0,0],k=[0,0],b=[0,0],l=[0,0];for(let i of indices){let y=te[i].y;n[y]++;k[y]+=+(hard[j][i]===y);b[y]+=(p[i]-y)**2;let v=Math.min(1-eps,Math.max(eps,p[i]));l[y]+=-Math.log(y?v:1-v)}return {ba:(k[0]/n[0]+k[1]/n[1])/2,brier:(b[0]/n[0]+b[1]/n[1])/2,logloss:(l[0]/n[0]+l[1]/n[1])/2}}
let idx=te.map((_,i)=>i),bas=met(pred[0],0,idx);check(Math.abs(bas.ba-.573618844975629)<1e-12&&Math.abs(met(pred[1],1,idx).ba-.54710)<.00001&&Math.abs(met(pred[2],2,idx).ba-.52391)<.00001&&Math.abs(met(pred[3],3,idx).ba-.50121)<.00001,"origin reproduction");
let seed=20261227;function rng(){seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return(seed>>>0)/4294967296}let boot=Array.from({length:1000},()=>{let ix=[];while(ix.length<te.length){let s=Math.floor(rng()*te.length);for(let z=0;z<30&&ix.length<te.length;z++)ix.push((s+z)%te.length)}return ix});
let results=names.map((name,j)=>{let m=met(pred[j],j,idx),z=hard[j].map((v,i)=>+(v===te[i].y)-+(hard[0][i]===te[i].y));let b=boot.map(ix=>{let n=[0,0],k=[0,0];for(let i of ix){n[te[i].y]++;k[te[i].y]+=z[i]}return(k[0]/n[0]+k[1]/n[1])/2}).sort((a,b)=>a-b);return{name,...m,delta:m.ba-bas.ba,lower:b[49],repairs:z.filter(v=>v===1).length,harms:z.filter(v=>v===-1).length,flips:hard[j].filter((v,i)=>v!==hard[0][i]).length,effectiveExperts:eff[j].reduce((s,v)=>s+v,0)/eff[j].length}});
return {fixtures:"PASS",data_fnv1a64:hash.toString(16),oof:oof.length,monitor:te.length,bestLL:names[best],results}
}
if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(run(require("fs").readFileSync(process.argv[2],"utf8")),null,2));
