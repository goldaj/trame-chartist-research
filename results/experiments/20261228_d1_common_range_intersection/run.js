function run(raw){
const A=(x,m)=>{if(!x)throw Error(m)};let h=0xcbf29ce484222325n;for(let i=0;i<raw.length;i++)h=((h^BigInt(raw.charCodeAt(i)))*0x100000001b3n)&0xffffffffffffffffn;A(h.toString(16)==="8bc16902c74ab2e0","hash");
function cents(s){A(/^\d+(?:\.\d{1,2})?$/.test(s),"decimal");let [a,b=""]=s.split(".");return 100*Number(a)+Number((b+"00").slice(0,2))}
const rows=raw.trimEnd().split("\n").slice(1).map(l=>{let a=l.split(",");return {d:Date.parse(a[0].replace(" ","T")),o:cents(a[1]),h:cents(a[2]),l:cents(a[3]),c:cents(a[4]),v:Math.round(Number(a[5])*1e8)}});A(rows.length===3653&&rows[0].d===Date.UTC(2012,0,1)&&rows.at(-1).d===Date.UTC(2021,11,31),"dates");A(rows.every((r,i)=>Number.isSafeInteger(r.v)&&r.v>=0&&r.l>0&&r.l<=Math.min(r.o,r.c)&&Math.max(r.o,r.c)<=r.h&&(!i||r.d-rows[i-1].d===86400000)),"grid");

const sum=a=>a.reduce((x,y)=>x+y,0);function rng(seed){return()=>{seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return(seed>>>0)/4294967296}}










function emit(a){
 let low=a.at(-1).l,high=a.at(-1).h,n=1,side=2;
 for(let i=a.length-2;i>=0;i--){
  let p=a[i];if(p.h<low){side=0;break}if(p.l>high){side=1;break}
  low=Math.max(low,p.l);high=Math.min(high,p.h);n++;
 }
 let age=n===8?3:n<=2?0:n<=4?1:2;
 let close=a.at(-1).c,place=close<low?0:close>high?2:1;
 return {low,high,n,side,age,place}
}
const names=["LAST","AGE","SIDE","PLACE","FIXED","LAG"],sizes=[2,8,24,24,6,24];
function key(a,b,l){let q=emit(a),p=emit(b),fixed=a.slice(-2),lo=Math.max(fixed[0].l,fixed[1].l),hi=Math.min(fixed[0].h,fixed[1].h),fc=fixed[1].c,f=fc<lo?0:fc>hi?2:1;return [l,4*l+q.age,12*l+3*q.age+q.side,12*l+3*q.age+q.place,3*l+f,12*l+3*p.age+p.side]}
let fixtures=0,hs=Array(9).fill(0),absent=0;const alphabet=[{l:0,h:1,c:0},{l:1,h:2,c:2},{l:0,h:2,c:1},{l:3,h:4,c:3}];
for(let z=0;z<65536;z++){let a=Array.from({length:8},(_,i)=>alphabet[(z>>(2*i))&3]),q=emit(a),b=a.slice(8-q.n),r=emit(a.map(x=>({l:4-x.h,h:4-x.l,c:4-x.c})));A(q.low===Math.max(...b.map(x=>x.l))&&q.high===Math.min(...b.map(x=>x.h))&&q.low<=q.high,"intersection");A(q.n===8?q.side===2:Math.max(q.low,a[7-q.n].l)>Math.min(q.high,a[7-q.n].h),"maximal");A(q.n===r.n&&q.age===r.age&&q.place===2-r.place&&(q.side===2?r.side===2:q.side===1-r.side),"reflection");hs[q.n]++;absent+=q.side===2;fixtures++}
const dirs=rows.slice(1).map((x,i)=>+(x.c>rows[i].c));const cases=[];
for(let t=8;t<rows.length-1;t++){let a=rows.slice(t-7,t+1),b=rows.slice(t-8,t),q=emit(a),k=key(a,b,dirs[t-1]);cases.push({k,y:dirs[t],d:rows[t+1].d,len:q.n,complete:q.side!==2})}
A(cases.every(c=>c.k.every((k,j)=>k>=0&&k<sizes[j])),"alphabet");
let out=[];for(let lo of [2015,2016,2017,2018,2019,2020]){let hi=lo===2020?2022:lo+1,tr=cases.filter(x=>x.d<Date.UTC(lo,0,1)),te=cases.filter(x=>x.d>=Date.UTC(lo,0,1)&&x.d<Date.UTC(hi,0,1)),y=te.map(x=>x.y),ix=y.map((_,i)=>i),r=rng(20261228+lo),all=[];function ba(v,ii){let n=[0,0],k=[0,0];for(let i of ii){n[y[i]]++;k[y[i]]+=v[i]}return(k[0]/n[0]+k[1]/n[1])/2}
let boots=Array.from({length:1000},()=>{let ii=[];while(ii.length<y.length){let k=Math.floor(r()*y.length);for(let z=0;z<30&&ii.length<y.length;z++)ii.push((k+z)%y.length)}return ii});
for(let j=0;j<names.length;j++){let s=sizes[j],a=Array.from({length:2},()=>Array(s).fill(0));for(let x of tr)a[x.y][x.k[j]]++;let p=te.map(x=>{let k=x.k[j],u=(a[0][k]+4/s)/(sum(a[0])+4),v=(a[1][k]+4/s)/(sum(a[1])+4);return v/(u+v)});A(p.every(x=>Number.isFinite(x)&&x>0&&x<1),"prob");all.push({d:p.map(x=>+(x>.5)),p,trainSupport:a[0].filter((x,k)=>x+a[1][k]>0).length,unseen:te.filter(x=>a[0][x.k[j]]+a[1][x.k[j]]===0).length})}
let results=all.map((a,j)=>{const ok=a.d.map((v,i)=>+(v===y[i]));function compare(b){let diff=ok.map((v,i)=>v-+(all[b].d[i]===y[i])),bt=boots.map(ii=>ba(diff,ii)).filter(Number.isFinite).sort((a,b)=>a-b);return {delta:ba(diff,ix),lower:bt[Math.floor(bt.length*.05)],repairs:diff.filter(v=>v===1).length,harms:diff.filter(v=>v===-1).length,flips:a.d.filter((v,i)=>v!==all[b].d[i]).length}}return {name:names[j],ba:ba(ok,ix),nll:-sum(a.p.map((p,i)=>Math.log(y[i]?p:1-p)))/y.length,trainSupport:a.trainSupport,unseen:a.unseen,vsLAST:compare(0),vsAGE:compare(1),vsFIXED:compare(4),vsLAG:compare(5)}});out.push({lo,hi,n:y.length,train:tr.length,closed:te.filter(x=>x.complete).length,durations:Array.from({length:17},(_,j)=>te.filter(x=>x.len===j).length),classes:[0,1].map(k=>y.filter(v=>v===k).length),results})}

return{fixtures,absent,hist:hs,windows:out}}
if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(run(require("fs").readFileSync(process.argv[2],"utf8")),null,2));
