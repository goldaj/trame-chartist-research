function run(raw){
const A=(x,m)=>{if(!x)throw Error(m)};let h=0xcbf29ce484222325n;for(let i=0;i<raw.length;i++)h=((h^BigInt(raw.charCodeAt(i)))*0x100000001b3n)&0xffffffffffffffffn;A(h.toString(16)==="8bc16902c74ab2e0","hash");
let rows=raw.trimEnd().split("\n").slice(1).map(l=>{let a=l.split(",");return {d:Date.parse(a[0].replace(" ","T")),c:+a[4],v:+a[5]}});A(rows.length===3653&&rows[0].d===Date.UTC(2012,0,1)&&rows.at(-1).d===Date.UTC(2021,11,31),"dates");A(rows.every((r,i)=>r.c>0&&(!i||r.d-rows[i-1].d===86400000)),"grid");
const med=a=>{let b=a.slice().sort((x,y)=>x-y),i=b.length>>1;return b.length%2?b[i]:(b[i-1]+b[i])/2};
function emit(hist,now){if(hist.length!==60||!now||!hist.every(Boolean))return null;let b=hist.slice().sort((x,y)=>x.e-y.e||x.t-y.t);let V=now.e<=b[19].e?0:now.e<=b[39].e?1:2;let S=+(now.a>med(b.slice(20*V,20*V+20).map(x=>x.a))),a=+(now.a>med(hist.map(x=>x.a))),R=+(now.r>med(hist.map(x=>x.r)));return {V,S,a,R}}
let fix=Array.from({length:60},(_,t)=>({t,e:t,a:t+1,r:1})),current={t:60,e:45,a:55,r:0};A(emit(fix,current).V===2,"tier");A(emit(fix,current).S===1&&emit(fix,{...current,a:40}).S===0,"surprise");A(JSON.stringify(emit(fix,current))===JSON.stringify(emit(fix.map(x=>({...x,e:x.e+3,r:x.r/20})),{...current,e:current.e+3,r:current.r/20})),"invariant");
function features(rows){let bars=rows.map((r,t)=>t&&r.v>0&&Number.isFinite(r.v)?{t,e:Math.log(r.v*r.c),a:Math.abs(Math.log(r.c/rows[t-1].c)),r:Math.abs(Math.log(r.c/rows[t-1].c))/(r.v*r.c)}:null);return bars.map((x,t)=>t>=61?emit(bars.slice(t-60,t),x):null)}
let tok=features(rows);A(JSON.stringify(tok.slice(0,1000))===JSON.stringify(features(rows.slice(0,1000))),"prefix");
let cases=[];for(let t=63;t<rows.length-1;t++){let X=tok[t],L=tok[t-2];if(!X||!L)continue;let now=+(rows[t].c>rows[t-1].c);cases.push({d:rows[t+1].d,y:+(rows[t+1].c>rows[t].c),X,L,k:[now,now*2+X.a,now*3+X.V,now*2+X.R,now*2+X.S,now*6+X.a*3+X.V,now*2+L.S,now*6+X.S*3+X.V]})}
let names=["LAST","A","V","R","S","AV","S-LAG","S-V"],size=[2,4,6,4,4,12,4,12],out=[];
for(let [lo,hi] of [[2015,2016],[2016,2017],[2017,2018],[2018,2019],[2019,2020],[2020,2022]]){let tr=cases.filter(x=>x.d<Date.UTC(lo,0,1)),te=cases.filter(x=>x.d>=Date.UTC(lo,0,1)&&x.d<Date.UTC(hi,0,1)),y=te.map(x=>x.y),counts=size.map(n=>[Array(n).fill(.5),Array(n).fill(.5)]);
for(let x of tr)x.k.forEach((v,j)=>counts[j][x.y][v]++);
let sum=a=>a.reduce((s,v)=>s+v,0),prob=counts.map(c=>c.map(a=>a.map(v=>v/sum(a)))),dec=prob.map((p,j)=>te.map(x=>+(p[1][x.k[j]]>p[0][x.k[j]])));
let ix=te.map((_,i)=>i),ba=(d,ix)=>{let n=[0,0],k=[0,0];for(let i of ix){n[y[i]]++;k[y[i]]+=d[i]}return(k[0]/n[0]+k[1]/n[1])/2};let seed=20261227+lo;function rng(){seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return(seed>>>0)/4294967296}let boots=Array.from({length:1000},()=>{let ix=[];while(ix.length<te.length){let j=Math.floor(rng()*te.length);for(let z=0;z<30&&ix.length<te.length;z++)ix.push((j+z)%te.length)}return ix});
function cmp(d,b){let delta=d.map((v,i)=>+(v===y[i])-+(b[i]===y[i])),bt=boots.map(ii=>ba(delta,ii)).filter(Number.isFinite).sort((a,b)=>a-b);return{delta:ba(delta,ix),lower:bt[Math.floor(bt.length*.05)],flips:d.filter((v,i)=>v!==b[i]).length,repairs:delta.filter(v=>v===1).length,harms:delta.filter(v=>v===-1).length}}

// Balanced-prior empirical information, with exact preservation of (coarse, label) and fine-cell counts under permutation.
function info(keys, n){
 const ct=[Array(n).fill(0),Array(n).fill(0)], ny=[0,0], coarse=[[],[]];
 for(let i=0;i<keys.length;i++){ct[y[i]][keys[i]]++;ny[y[i]]++}
 const per=n/2, zc=ct.map(a=>[sum(a.slice(0,per)),sum(a.slice(per))]);
 let I=0,detailBA=0,coarseBA=0;
 for(let z=0;z<2;z++){
   const pz=zc.map((a,j)=>a[z]/(2*ny[j])),m=pz[0]+pz[1];
   coarseBA+=Math.max(...pz);
   for(let j=z*per;j<(z+1)*per;j++){
     const px=ct.map((a,k)=>a[j]/(2*ny[k])),w=px[0]+px[1];detailBA+=Math.max(...px);
     if(w>0)for(let k=0;k<2;k++)if(px[k]>0)I+=px[k]*Math.log(px[k]*m/(w*pz[k]));
   }
 }
 const gain=detailBA-coarseBA;A(I>=-1e-12&&gain>=-1e-12&&gain<=Math.sqrt(Math.max(0,I)/2)+1e-10,"information bound");
 return {I,coarseBA,detailBA,gain}
}
let idxBy=[ix.filter(i=>te[i].k[0]===0),ix.filter(i=>te[i].k[0]===1)];
let rngP=20261227+lo*431;function randP(){rngP^=rngP<<13;rngP^=rngP>>>17;rngP^=rngP<<5;return(rngP>>>0)/4294967296}
function loss(v,j){let p=prob[j][1][v]/(prob[j][1][v]+prob[j][0][v]);return p}
let nll=(a,ii)=>{let nx=[0,0],s=[0,0];for(let i of ii){nx[y[i]]++;s[y[i]]+=a[i]}return .5*(s[0]/nx[0]+s[1]/nx[1])};
let losses=prob.map((p,j)=>te.map(x=>{let q=loss(x.k[j],j);return -Math.log(x.y?q:1-q)}));
let diag=[];
for(let j=1;j<names.length;j++){
  const keys=te.map(x=>x.k[j]), n=size[j], observed=info(keys,n), sims=[];
  for(let b=0;b<200;b++){let k=keys.slice();for(let ii of idxBy){for(let z=ii.length-1;z>0;z--){let a=ii[z],c=ii[Math.floor(randP()*(z+1))];[k[a],k[c]]=[k[c],k[a]]}}sims.push(info(k,n).I)}
  sims.sort((a,b)=>a-b);
  let d=losses[0].map((v,i)=>v-losses[j][i]),bs=boots.map(ii=>nll(d,ii)).filter(Number.isFinite).sort((a,b)=>a-b);
  diag.push({name:names[j],observed,placebo95:sims[189],pEmpirical:(1+sims.filter(x=>x>=observed.I-1e-14).length)/201,nllBalanced:nll(losses[j],ix),nllBase:nll(losses[0],ix),nllGain:nll(d,ix),nllGainLower:bs[Math.floor(bs.length*.05)]})
}

out.push({lo,hi,diagnostics:diag,train:tr.length,test:te.length,s_count:te.filter(x=>x.X.S).length,discordA:te.filter(x=>x.X.S!==x.X.a).length,discordR:te.filter(x=>x.X.S!==x.X.R).length,discordL:te.filter(x=>x.X.S!==x.L.S).length,results:dec.map((d,j)=>({name:names[j],ba:ba(d.map((v,i)=>+(v===y[i])),ix),vsLAST:cmp(d,dec[0]),vsAV:cmp(d,dec[5])}))});}
return {fixtures:"PASS",data_fnv1a64:h.toString(16),windows:out}}

