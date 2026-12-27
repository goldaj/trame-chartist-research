function run(raw){
let assert=(x,m)=>{if(!x)throw Error(m)};
let h=0xcbf29ce484222325n;for(let i=0;i<raw.length;i++)h=((h^BigInt(raw.charCodeAt(i)))*0x100000001b3n)&0xffffffffffffffffn;assert(h.toString(16)==="8bc16902c74ab2e0","hash");
let rows=raw.trimEnd().split("\n").slice(1).map(l=>{let a=l.split(",");return {d:Date.parse(a[0].replace(" ","T")),c:+a[4]}});assert(rows.length===3653&&rows[0].d===Date.UTC(2012,0,1)&&rows.at(-1).d===Date.UTC(2021,11,31),"dates");assert(rows.every((r,i)=>r.c>0&&(!i||r.d-rows[i-1].d===86400000)),"grid");let s=rows.slice(1).map((r,i)=>+(r.c>rows[i].c));
function states(s){let last=-1,age=0,prev=[],closed=0,out=[];for(let v of s){if(v===last)age++;else{if(age){if(closed>0)prev.push(age);closed++}age=1;last=v}out.push(prev.length>=2?[v,Math.min(7,age-1),age,closed]:null)}return out}
let test=[0,0,1,1,0,1,1,1,0,0,1],st=states(test);for(let n=1;n<test.length;n++)assert(JSON.stringify(states(test.slice(0,n)))===JSON.stringify(st.slice(0,n)),"prefix");
let states_=states(s),data=[];for(let t=0;t<s.length-1;t++){let f=states_[t];if(f)data.push({f,y:s[t+1],end:+(s[t+1]!==s[t]),d:rows[t+2].d})}
let names=["LAST","HAZARD","AGE-W","RUN-W","SIGN-W","SHIFT-W"],res=[],seed=20261227;
function rng(){seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return(seed>>>0)/4294967296}
function norm(w){let sum=w.reduce((a,b)=>a+b,0);let q=w.map(v=>v*w.length/sum);assert(Math.abs(q.reduce((s,v)=>s+v,0)-w.length)<1e-8,"weight sum");return q}
function fit(tr,te,w,signOnly){let mk=n=>Array.from({length:n},()=>[0,0,0,0]);let ls=mk(2),age=mk(16),prior=tr.reduce((s,r)=>s+r.y,0)/tr.length;for(let i=0;i<tr.length;i++){let r=tr[i],v=w[i],k=r.f[0]*8+r.f[1];for(let c of [ls[r.f[0]],age[k]]){c[0]++;c[1]+=v;c[2]+=v*v;c[3]+=v*r.end}}
const support=c=>c[0]>=20&&c[1]*c[1]/Math.max(c[2],1e-12)>=20,kt=c=>(c[3]+.5)/(c[1]+1);let repl=0;
let pred=te.map(r=>{let [s,a]=r.f,k=s*8+a,l=ls[s],c=age[k];let h;if(!signOnly&&support(c))h=kt(c);else if(support(l)){h=kt(l);repl+=+(!signOnly)}else{repl++;return 0}return +((s?1-h:h)>prior)});
return {pred,repl,neff:w.reduce((s,v)=>s+v,0)**2/w.reduce((s,v)=>s+v*v,0)}}
for(let yr of [2015,2016,2017,2018,2019,2020]){
let a=Date.UTC(yr,0,1),b=Date.UTC(yr+(yr===2020?2:1),0,1),tr=data.filter(r=>r.d<a),te=data.filter(r=>r.d>=a&&r.d<b);assert(tr.at(-1).d<te[0].d,"chronology");
let counts=new Map();for(let r of tr)counts.set(r.f[3],(counts.get(r.f[3])||0)+1);let r0=tr.map(r=>1/counts.get(r.f[3])),totals=new Map();for(let i=0;i<tr.length;i++)totals.set(tr[i].f[3],(totals.get(tr[i].f[3])||0)+r0[i]);assert([...totals.values()].every(v=>Math.abs(v-1)<1e-12),"each run weight1");
let uniform=tr.map(()=>1),age=norm(tr.map(r=>1/r.f[2])),rw=norm(r0),shift=rw.map((_,i)=>rw[(i+30)%rw.length]);assert(Math.abs(shift.reduce((s,v)=>s+v*v,0)-rw.reduce((s,v)=>s+v*v,0))<1e-8,"placebo");
let fs=[fit(tr,te,uniform,true),fit(tr,te,uniform,false),fit(tr,te,age,false),fit(tr,te,rw,false),fit(tr,te,rw,true),fit(tr,te,shift,false)],pred=fs.map(v=>v.pred);
let y=te.map(r=>r.y),idx=te.map((_,i)=>i),ba=p=>{let n=[0,0],k=[0,0];for(let i of idx){n[y[i]]++;k[y[i]]+=+(p[i]===y[i])}return(k[0]/n[0]+k[1]/n[1])/2};
seed=20261227;let boot=Array.from({length:1000},()=>{let ix=[];while(ix.length<te.length){let s=Math.floor(rng()*te.length);for(let z=0;z<30&&ix.length<te.length;z++)ix.push((s+z)%te.length)}return ix});
let scores=names.map((name,j)=>{let p=pred[j],bp=pred[0],d=p.map((v,i)=>+(v===y[i])-+(bp[i]===y[i]));let b=boot.map(ix=>{let n=[0,0],c=[0,0];for(let i of ix){n[y[i]]++;c[y[i]]+=d[i]}return(c[0]/n[0]+c[1]/n[1])/2}).sort((a,b)=>a-b);
return{name,ba:ba(p),delta:ba(p)-ba(bp),lower:b[49],vsHazard:ba(p)-ba(pred[1]),repairs:d.filter(v=>v===1).length,harms:d.filter(v=>v===-1).length,flips:p.filter((v,i)=>v!==bp[i]).length,neff:fs[j].neff,fallback:fs[j].repl}});
res.push({period:yr===2020?"2020–21":String(yr),train:tr.length,test:te.length,runs:counts.size,scores})}
return{fixtures:"PASS",data_fnv1a64:h.toString(16),results:res}
}
if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(run(require("fs").readFileSync(process.argv[2],"utf8")),null,2));
