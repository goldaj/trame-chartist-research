function run(raw){
const A=(x,m)=>{if(!x)throw Error(m)};let h=0xcbf29ce484222325n;for(let i=0;i<raw.length;i++)h=((h^BigInt(raw.charCodeAt(i)))*0x100000001b3n)&0xffffffffffffffffn;A(h.toString(16)==="8bc16902c74ab2e0","hash");
const rows=raw.trimEnd().split("\n").slice(1).map(l=>{let a=l.split(",");return {d:Date.parse(a[0].replace(" ","T")),c:+a[4]}});A(rows.length===3653&&rows[0].d===Date.UTC(2012,0,1)&&rows.at(-1).d===Date.UTC(2021,11,31),"dates");A(rows.every((r,i)=>r.c>0&&(!i||r.d-rows[i-1].d===86400000)),"grid");

const sum=a=>a.reduce((x,y)=>x+y,0);function rng(seed){return()=>{seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return(seed>>>0)/4294967296}}
let cases=[];for(let t=1;t<rows.length-1;t++)cases.push({x:+(rows[t].c>rows[t-1].c),y:+(rows[t+1].c>rows[t].c),d:rows[t+1].d});
function fit(a){
 let f=[0,1].map(y=>{let q=[2,2];for(let z of a)if(z.y===y)q[z.x]++;let n=sum(q);return q.map(v=>v/n)});return [0,1].map(x=>f[1][x]/(f[0][x]+f[1][x]))
}
function pairs(a,gap,phase){
 let selected=[],votes=[0,0,0];
 for(let i=phase;i+gap<a.length;i+=gap+2){let u=a[i],v=a[i+gap];if(u.x===v.x)continue;let d=(u.x===1?u.y-v.y:v.y-u.y);votes[d+1]++;selected.push(u,v)}
 const p=(votes[2]+.5)/(votes[0]+votes[2]+1);return {p:[1-p,p],votes,selected};
}
let checks=0;for(let n=1;n<12;n++)for(let a=0;a<=n;a++)for(let b=0;b<=n;b++){let z=[...Array.from({length:n},(_,i)=>({x:1,y:+(i<a)})),...Array.from({length:n},(_,i)=>({x:0,y:+(i<b)}))],f=fit(z);A(Math.sign(f[1]-.5)===Math.sign(a-b)&&Math.sign(f[0]-.5)===Math.sign(b-a),"equal x implies paired orientation");checks++}
let out=[];for(let lo of [2015,2016,2017,2018,2019,2020]){
 let hi=lo===2020?2022:lo+1,tr=cases.filter(x=>x.d<Date.UTC(lo,0,1)),te=cases.filter(x=>x.d>=Date.UTC(lo,0,1)&&x.d<Date.UTC(hi,0,1)),y=te.map(x=>x.y),ix=y.map((_,i)=>i),r=rng(20261228+lo);
 let p=pairs(tr,2,0),q=pairs(tr,2,1),a=pairs(tr,1,0),b=pairs(tr,7,0);
 let names=["LAST","PAIR2","SUBSET2","PAIR2-PHASE1","SUBSET2-PHASE1","ADJACENT","PAIR7","SUBSET7"];
 let tables=[fit(tr),p.p,fit(p.selected),q.p,fit(q.selected),a.p,b.p,fit(b.selected)];
 let ps=tables.map(t=>te.map(x=>t[x.x])),dec=ps.map(v=>v.map(q=>+(q>.5+1e-12)));
 function ba(v,ii){let n=[0,0],k=[0,0];for(let i of ii){n[y[i]]++;k[y[i]]+=v[i]}return(k[0]/n[0]+k[1]/n[1])/2}
 let boots=Array.from({length:1000},()=>{let ii=[];while(ii.length<y.length){let k=Math.floor(r()*y.length);for(let z=0;z<30&&ii.length<y.length;z++)ii.push((k+z)%y.length)}return ii});
 let results=names.map((name,j)=>{let ok=dec[j].map((v,i)=>+(v===y[i]));let diff=ok.map((v,i)=>v-+(dec[0][i]===y[i])),bt=boots.map(ii=>ba(diff,ii)).filter(Number.isFinite).sort((a,b)=>a-b);return {name,ba:ba(ok,ix),raw:sum(ok)/ok.length,vsLAST:{delta:ba(diff,ix),lower:bt[Math.floor(bt.length*.05)],repairs:[0,1].map(k=>diff.filter((v,i)=>v===1&&y[i]===k).length),harms:[0,1].map(k=>diff.filter((v,i)=>v===-1&&y[i]===k).length),flips:dec[j].filter((v,i)=>v!==dec[0][i]).length}}});
 for(let [i,j] of [[1,2],[3,4],[6,7]])A(dec[i].every((v,k)=>v===dec[j][k]),"paired/subset direction identity");
 out.push({lo,hi,train:tr.length,n:y.length,train_pairs:[p,q,a,b].map(z=>({v:z.votes,n:z.selected.length})),results})
}return {checks,windows:out}}
if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(run(require("fs").readFileSync(process.argv[2],"utf8")),null,2));