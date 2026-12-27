function run(raw){
const A=(x,m)=>{if(!x)throw Error(m)};let h=0xcbf29ce484222325n;for(let i=0;i<raw.length;i++)h=((h^BigInt(raw.charCodeAt(i)))*0x100000001b3n)&0xffffffffffffffffn;A(h.toString(16)==="8bc16902c74ab2e0","hash");
let rows=raw.trimEnd().split("\n").slice(1).map(l=>{let a=l.split(",");return {d:Date.parse(a[0].replace(" ","T")),c:+a[4],v:+a[5]}});A(rows.length===3653&&rows[0].d===Date.UTC(2012,0,1)&&rows.at(-1).d===Date.UTC(2021,11,31),"dates");A(rows.every((r,i)=>r.c>0&&(!i||r.d-rows[i-1].d===86400000)),"grid");
const avg=a=>a.reduce((s,v)=>s+v,0)/a.length;
function emit(hist,now){
 if(hist.length!==20||!hist.every(x=>x.v>0&&Number.isFinite(x.v)))return null;
 const x=hist.map(r=>Math.log(r.c/now.c)),v=hist.map(r=>r.v),tot=v.reduce((s,x)=>s+x,0);
 const signed=w=>+(x.reduce((s,z,i)=>s+z*w[i],0)/tot<0);
 return {E:+(avg(x)<0),W:signed(v),REV:signed(v.slice().reverse()),ROT:signed(v.slice(1).concat(v[0]))}
}
let fix=Array.from({length:20},(_,i)=>({c:i===19?2:1,v:i===19?100:1})),current={c:1.2};let q=emit(fix,current);A(q.E===1&&q.W===0&&q.REV===1,"ordering");A(JSON.stringify(q)===JSON.stringify(emit(fix.map(x=>({c:x.c*3,v:x.v*7})),{c:current.c*3})),"scale");
function features(rows){return rows.map((r,t)=>t>=20?emit(rows.slice(t-20,t),r):null)}
let tok=features(rows);A(JSON.stringify(tok.slice(0,1000))===JSON.stringify(features(rows.slice(0,1000))),"prefix");
let cases=[];for(let t=21;t<rows.length-1;t++){let X=tok[t],L=tok[t-1];if(!X||!L)continue;let now=+(rows[t].c>rows[t-1].c);cases.push({d:rows[t+1].d,y:+(rows[t+1].c>rows[t].c),X,L,k:[now,now*2+X.E,now*2+X.W,now*2+X.REV,now*2+X.ROT,now*4+2*X.E+X.W,now*4+2*L.W+X.W,now*4+2*L.E+X.E]})}
let names=["LAST","E","W","REV","ROT","BOTH","W-CROSS","E-CROSS"],size=[2,4,4,4,4,8,8,8],out=[];
for(let [lo,hi] of [[2015,2016],[2016,2017],[2017,2018],[2018,2019],[2019,2020],[2020,2022]]){let tr=cases.filter(x=>x.d<Date.UTC(lo,0,1)),te=cases.filter(x=>x.d>=Date.UTC(lo,0,1)&&x.d<Date.UTC(hi,0,1)),y=te.map(x=>x.y),counts=size.map(n=>[Array(n).fill(.5),Array(n).fill(.5)]);
for(let x of tr)x.k.forEach((v,j)=>counts[j][x.y][v]++);
let sum=a=>a.reduce((s,v)=>s+v,0),prob=counts.map(c=>c.map(a=>a.map(v=>v/sum(a)))),dec=prob.map((p,j)=>te.map(x=>+(p[1][x.k[j]]>p[0][x.k[j]])));
let ix=te.map((_,i)=>i),ba=(d,ix)=>{let n=[0,0],k=[0,0];for(let i of ix){n[y[i]]++;k[y[i]]+=d[i]}return(k[0]/n[0]+k[1]/n[1])/2};let seed=20261227+lo;function rng(){seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return(seed>>>0)/4294967296}let boots=Array.from({length:1000},()=>{let ix=[];while(ix.length<te.length){let j=Math.floor(rng()*te.length);for(let z=0;z<30&&ix.length<te.length;z++)ix.push((j+z)%te.length)}return ix});
function cmp(d,b){let delta=d.map((v,i)=>+(v===y[i])-+(b[i]===y[i])),bt=boots.map(ii=>ba(delta,ii)).filter(Number.isFinite).sort((a,b)=>a-b);return{delta:ba(delta,ix),lower:bt[Math.floor(bt.length*.05)],flips:d.filter((v,i)=>v!==b[i]).length,repairs:delta.filter(v=>v===1).length,harms:delta.filter(v=>v===-1).length}}
out.push({lo,hi,train:tr.length,test:te.length,w_count:te.filter(x=>x.X.W).length,discordE:te.filter(x=>x.X.W!==x.X.E).length,discordREV:te.filter(x=>x.X.W!==x.X.REV).length,discordROT:te.filter(x=>x.X.W!==x.X.ROT).length,results:dec.map((d,j)=>({name:names[j],ba:ba(d.map((v,i)=>+(v===y[i])),ix),vsLAST:cmp(d,dec[0]),vsE:cmp(d,dec[1]),vsREV:cmp(d,dec[3]),vsECROSS:cmp(d,dec[7])}))});}
return {fixtures:"PASS",data_fnv1a64:h.toString(16),windows:out}}

