function run(raw){
let assert=(x,m)=>{if(!x)throw Error(m)};
let h=0xcbf29ce484222325n;for(let i=0;i<raw.length;i++)h=((h^BigInt(raw.charCodeAt(i)))*0x100000001b3n)&0xffffffffffffffffn;assert(h.toString(16)==="8bc16902c74ab2e0","hash");
let rows=raw.trimEnd().split("\n").slice(1).map(l=>{let a=l.split(",");return {d:Date.parse(a[0].replace(" ","T")),c:+a[4]}});assert(rows.length===3653&&rows[0].d===Date.UTC(2012,0,1)&&rows.at(-1).d===Date.UTC(2021,11,31),"dates");assert(rows.every((r,i)=>r.c>0&&(!i||r.d-rows[i-1].d===86400000)),"grid");let s=rows.slice(1).map((r,i)=>+(r.c>rows[i].c));
const cat=n=>n===1?0:n<=3?1:2;
function states(s){let last=-1,age=0,prev=[],closed=0,out=[];for(let v of s){if(v===last)age++;else{if(age){if(closed>0)prev.push(age);closed++}age=1;last=v}out.push(prev.length>=2?[v,Math.min(7,age-1),cat(prev.at(-1)),cat(prev.at(-2))]:null)}return out}
let test=[0,0,1,1,0,1,1,1,0,0,1];let st=states(test);for(let n=1;n<test.length;n++)assert(JSON.stringify(states(test.slice(0,n)))===JSON.stringify(st.slice(0,n)),"prefix");
function pava(cells,inc){let blocks=[];for(let i=0;i<cells.length;i++){let [n,k]=cells[i];blocks.push({i,j:i,n:n+1,k:k+.5});while(blocks.length>1){let b=blocks.at(-1),a=blocks.at(-2);if(inc?a.k/a.n<=b.k/b.n:a.k/a.n>=b.k/b.n)break;blocks.pop();blocks.pop();blocks.push({i:a.i,j:b.j,n:a.n+b.n,k:a.k+b.k})}}let out=[];for(let b of blocks)for(let i=b.i;i<=b.j;i++)out.push(b.k/b.n);assert(out.every((v,i)=>!i||(inc?v>=out[i-1]:v<=out[i-1])),"monotone");return out}
let states_=states(s),data=[];for(let t=0;t<s.length-1;t++){let f=states_[t];if(f)data.push({f,y:s[t+1],end:+(s[t+1]!==s[t]),d:rows[t+2].d})}
let names=["LAST","HAZARD","INC","DEC","PREV","PLACEBO"],res=[],seed=20261227;
function rng(){seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return(seed>>>0)/4294967296}
for(let yr of [2015,2016,2017,2018,2019,2020]){
let a=Date.UTC(yr,0,1),b=Date.UTC(yr+(yr===2020?2:1),0,1),tr=data.filter(r=>r.d<a),te=data.filter(r=>r.d>=a&&r.d<b);assert(tr.at(-1).d<te[0].d,"split");
let prior=tr.reduce((s,r)=>s+r.y,0)/tr.length;
let mk=n=>Array.from({length:n},()=>[0,0]);let last=mk(2),age=mk(16),prev=mk(48),placebo=mk(48);for(let r of tr){let [s,a,p,l]=r.f,k=s*8+a;for(let cell of [last[s],age[k],prev[3*k+p],placebo[3*k+l]]){cell[0]++;cell[1]+=r.end}}
assert([last,age,prev,placebo].every(c=>c.reduce((s,v)=>s+v[0],0)===tr.length),"risk count");
let inc=pava(age.slice(0,8),true).concat(pava(age.slice(8),true)),dec=pava(age.slice(0,8),false).concat(pava(age.slice(8),false)),kt=c=>(c[1]+.5)/(c[0]+1);
let pred=names.map(()=>[]),fallback=[0,0,0,0,0,0];
for(let r of te){let [s,a,p,l]=r.f,k=s*8+a,hl=kt(last[s]),ha=age[k][0]>=20?kt(age[k]):hl,hp=prev[3*k+p][0]>=20?kt(prev[3*k+p]):ha,hpl=placebo[3*k+l][0]>=20?kt(placebo[3*k+l]):ha;if(age[k][0]<20)fallback[1]++;if(prev[3*k+p][0]<20)fallback[4]++;if(placebo[3*k+l][0]<20)fallback[5]++;
[hl,ha,inc[k],dec[k],hp,hpl].map(h=>+( (s?1-h:h)>prior)).forEach((v,j)=>pred[j].push(v))}
let y=te.map(r=>r.y),idx=te.map((_,i)=>i),ba=p=>{let n=[0,0],k=[0,0];for(let i of idx){n[y[i]]++;k[y[i]]+=+(p[i]===y[i])}return(k[0]/n[0]+k[1]/n[1])/2};
seed=20261227;let boot=Array.from({length:1000},()=>{let ix=[];while(ix.length<te.length){let s=Math.floor(rng()*te.length);for(let z=0;z<30&&ix.length<te.length;z++)ix.push((s+z)%te.length)}return ix});
let scores=names.map((name,j)=>{let p=pred[j],bp=pred[0],d=p.map((v,i)=>+(v===y[i])-+(bp[i]===y[i]));let b=boot.map(ix=>{let n=[0,0],c=[0,0];for(let i of ix){n[y[i]]++;c[y[i]]+=d[i]}return(c[0]/n[0]+c[1]/n[1])/2}).sort((a,b)=>a-b),n=[0,0],fl=[0,0],rp=[0,0];for(let i of idx){n[y[i]]++;fl[y[i]]+=+(p[i]!==bp[i]);rp[y[i]]+=+(d[i]===1)}
return{name,ba:ba(p),delta:ba(p)-ba(bp),lower:b[49],repairs:d.filter(v=>v===1).length,harms:d.filter(v=>v===-1).length,flips:p.filter((v,i)=>v!==bp[i]).length,changedMass:(fl[0]/n[0]+fl[1]/n[1])/2,oracleRepairMass:(rp[0]/n[0]+rp[1]/n[1])/2,fallback:fallback[j]}});
res.push({period:yr===2020?"2020–21":String(yr),train:tr.length,test:te.length,scores})}
return{fixtures:"PASS",data_fnv1a64:h.toString(16),results:res}
}
if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(run(require("fs").readFileSync(process.argv[2],"utf8")),null,2));
