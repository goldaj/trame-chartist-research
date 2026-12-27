function run(raw){
const A=(x,m)=>{if(!x)throw Error(m)};
let h=0xcbf29ce484222325n;for(let i=0;i<raw.length;i++)h=((h^BigInt(raw.charCodeAt(i)))*0x100000001b3n)&0xffffffffffffffffn;A(h.toString(16)==="8bc16902c74ab2e0","hash");
const rows=raw.trimEnd().split("\n").slice(1).map(l=>{let a=l.split(",");return {d:Date.parse(a[0].replace(" ","T")),c:+a[4]}});A(rows.length===3653&&rows[0].d===Date.UTC(2012,0,1)&&rows.at(-1).d===Date.UTC(2021,11,31),"dates");A(rows.every((r,i)=>r.c>0&&(!i||r.d-rows[i-1].d===86400000)),"grid");
const s=rows.slice(1).map((r,i)=>+(r.c>rows[i].c));
const cases=[];for(let t=7;t<s.length-1;t++){let w=s.slice(t-7,t+1);cases.push({k:[w[7],w.reduce((a,b)=>a+b,0),w.reduce((a,b)=>a*2+b,0)],y:s[t+1],d:rows[t+2].d})}
const sizes=[2,9,256],names=["LAST","BAG","WORD"],sum=a=>a.reduce((a,b)=>a+b,0),tiny=1e-12;
function fit(xs,j){let f=[0,1].map(()=>Array(sizes[j]).fill(.5));xs.forEach(x=>f[x.y][x.k[j]]++);return f.map(a=>{let z=sum(a);return a.map(v=>v/z)})}
const pre=cases.filter(x=>x.d<Date.UTC(2015,0,1)),models=[fit(pre,0),fit(pre,2)];
function p(j,x){const f=models[j],k=x.k[j===0?0:2];let v=f[1][k]/(f[1][k]+f[0][k]);A(v>0&&v<1,"probability");return v}
function loss(v,y){return -Math.log(y?v:1-v)}
function features(x,prev,lag){A(prev.d+86400000===x.d&&lag.d+86400000===prev.d,"chronological");A(prev.y===x.k[0]&&lag.y===prev.k[0],"observed target alignment");
let z={q:x.k[0],wp:p(1,x),wloss:loss(p(1,prev),prev.y),lloss:loss(p(0,prev),prev.y),lagloss:loss(p(1,lag),lag.y),err:+((p(1,prev)>.5)!==!!prev.y),conf:Math.abs(p(1,x)-.5)};return z}
A(loss(.9,1)<loss(.9,0),"loss");
const zz=[];for(let i=2;i<cases.length;i++){let x=cases[i],prev=cases[i-1],lag=cases[i-2];let z=features(x,prev,lag);A(JSON.stringify(z)===JSON.stringify(features({...x,y:1-x.y},prev,lag)),"future invariance");zz.push({...z,y:x.y,d:x.d})}
const tr=zz.filter(x=>x.d>=Date.UTC(2015,0,1)&&x.d<Date.UTC(2017,0,1)),teall=zz.filter(x=>x.d>=Date.UTC(2017,0,1));A(pre.at(-1).d<tr[0].d&&tr.at(-1).d<teall[0].d,"split");
function med(a){let b=a.slice().sort((x,y)=>x-y),n=b.length;return (b[Math.floor((n-1)/2)]+b[Math.floor(n/2)])/2}
let cut={w:med(tr.map(x=>x.wloss)),l:med(tr.map(x=>x.lloss)),c:med(tr.map(x=>x.conf))};
function key(x){let w=+(x.wloss>cut.w),l=+(x.lloss>cut.l);return [x.q,0,2*x.q+x.err,2*x.q+w,2*x.q+(x.lagloss>cut.w),2*x.q+l,4*x.q+2*w+l,2*x.q+(x.conf>cut.c)]}
const labels=["LAST","WORD-FROZEN","ERR","SURPRISE","SURPRISE-LAG","LAST-SURPRISE","JOINT","CONF"],cells=[2,2,4,4,4,4,8,4];
const corrected=labels.map((_,j)=>{if(j===1)return null;let f=[0,1].map(()=>Array(cells[j]).fill(.5));for(let x of tr)f[x.y][key(x)[j]]++;return f.map(a=>{let z=sum(a);return a.map(v=>v/z)})});
function rng(seed){return()=>{seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return(seed>>>0)/4294967296}}
let windows=[];
for(let [lo,hi] of [[2017,2018],[2018,2019],[2019,2020],[2020,2022]]){let te=teall.filter(x=>x.d>=Date.UTC(lo,0,1)&&x.d<Date.UTC(hi,0,1)),y=te.map(x=>x.y),ix=y.map((_,i)=>i),r=rng(20261227+lo);
let dec=labels.map((_,j)=>te.map(x=>j===1?+(x.wp>.5):+(corrected[j][1][key(x)[j]]>corrected[j][0][key(x)[j]])));
function ba(v,ii){let n=[0,0],k=[0,0];for(let i of ii){n[y[i]]++;k[y[i]]+=v[i]}return(k[0]/n[0]+k[1]/n[1])/2}
let boots=Array.from({length:1000},()=>{let ii=[];while(ii.length<y.length){let k=Math.floor(r()*y.length);for(let z=0;z<30&&ii.length<y.length;z++)ii.push((k+z)%y.length)}return ii});
let results=labels.map((name,j)=>{let ok=dec[j].map((v,i)=>+(v===y[i]));function cmp(b){let diff=ok.map((v,i)=>v-+(dec[b][i]===y[i])),bt=boots.map(ii=>ba(diff,ii)).filter(Number.isFinite).sort((a,b)=>a-b);return {delta:ba(diff,ix),lower:bt[Math.floor(bt.length*.05)],flips:diff.filter(v=>v!==0).length,repairs:diff.filter(v=>v===1).length,harms:diff.filter(v=>v===-1).length}}
return {name,ba:ba(ok,ix),vsLast:cmp(0),vsWord:cmp(1)}});
windows.push({lo,hi,n:y.length,discordSurpriseErr:te.filter(x=>(x.wloss>cut.w)!==!!x.err).length,discordSurpriseLag:te.filter(x=>(x.wloss>cut.w)!==(x.lagloss>cut.w)).length,results})}return {fixtures:"PASS",pretrain:pre.length,train:tr.length,windows}
}
if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(run(require("fs").readFileSync(process.argv[2],"utf8")),null,2));
