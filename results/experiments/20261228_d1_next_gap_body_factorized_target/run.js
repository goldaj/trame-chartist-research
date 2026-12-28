function run(raw){
const A=(x,m)=>{if(!x)throw Error(m)};let h=0xcbf29ce484222325n;for(let i=0;i<raw.length;i++)h=((h^BigInt(raw.charCodeAt(i)))*0x100000001b3n)&0xffffffffffffffffn;A(h.toString(16)==="8bc16902c74ab2e0","hash");
function cents(s){A(/^\d+(?:\.\d{1,2})?$/.test(s),"decimal");let [a,b=""]=s.split(".");return 100*Number(a)+Number((b+"00").slice(0,2))}
const rows=raw.trimEnd().split("\n").slice(1).map(l=>{let a=l.split(",");return {d:Date.parse(a[0].replace(" ","T")),o:cents(a[1]),h:cents(a[2]),l:cents(a[3]),c:cents(a[4])}});A(rows.length===3653&&rows[0].d===Date.UTC(2012,0,1)&&rows.at(-1).d===Date.UTC(2021,11,31),"dates");A(rows.every((r,i)=>r.l>0&&r.l<=Math.min(r.o,r.c)&&Math.max(r.o,r.c)<=r.h&&(!i||r.d-rows[i-1].d===86400000)),"grid");
const sum=a=>a.reduce((x,y)=>x+y,0);function rng(seed){return()=>{seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return(seed>>>0)/4294967296}}



function fields(t){let z=rows[t],g=z.o-rows[t-1].c,b=z.c-z.o,r=z.h-z.l;A(g+b===z.c-rows[t-1].c,"net");return [Math.sign(g)+1,Math.sign(b)+1,g===0?0:4*Math.abs(g)<=r?1:Math.abs(g)<=r?2:3]}
let fixtures=0;for(let a=0;a<3**6;a++){let n=a,j=[];for(let i=0;i<6;i++){j.push(n%3+.5);n=Math.floor(n/3)}let N=sum(j),g=[0,1,2].map(x=>(j[x]+j[x+3])/N),p=[0,1,2].map(x=>j[x+3]/(j[x]+j[x+3]));A(Math.abs(sum(g.map((v,i)=>v*p[i]))-sum(j.slice(3))/N)<1e-12,"total");fixtures++}
const cases=[];for(let t=3;t<rows.length-1;t++){let l=+(rows[t].c>rows[t-1].c),a=fields(t),b=fields(t-1),z=rows[t+1],g=Math.sign(Math.abs(z.o-rows[t].c)-Math.abs(z.c-z.o))+1;cases.push({d:z.d,y:+(z.c>rows[t].c),l,g,k:[l,4*l+a[2],36*l+12*a[0]+4*a[1]+a[2],36*l+12*b[0]+4*a[1]+b[2]]})}
const names=["LAST","REL-DIRECT","FULL-DIRECT","LAG-DIRECT","MIX-LAST","MIX-REL","MIX-FULL","MIX-LAG","ORACLE-GROUP"],sizes=[2,8,72,72];
function fit(tr,te){let N=[0,1].map(y=>tr.filter(x=>x.y===y).length);let weights=N.map(v=>tr.length/(2*v));let Q=Array.from({length:2},()=>Array.from({length:3},()=>[.5,.5]));for(let x of tr)Q[x.l][x.g][x.y]+=weights[x.y];let cond=Q.map(z=>z.map(v=>v[1]/sum(v)));
let dir=[],mix=[],groups=[];for(let j=0;j<4;j++){let k=sizes[j],f=[0,1].map(y=>{let a=Array(k).fill(4/k);for(let x of tr)if(x.y===y)a[x.k[j]]++;let n=sum(a);return a.map(v=>v/n)});let q=f[1].map((v,i)=>v/(v+f[0][i]));dir.push(te.map(x=>q[x.k[j]]));
let F=Array.from({length:k},()=>Array(3).fill(4/(3*k)));for(let x of tr)F[x.k[j]][x.g]+=weights[x.y];F=F.map(v=>v.map(z=>z/sum(v)));let p=te.map(x=>F[x.k[j]]);groups.push(p);mix.push(te.map((x,i)=>sum(p[i].map((z,g)=>z*cond[x.l][g]))))}return {ps:[...dir,...mix,te.map(x=>cond[x.l][x.g])],groups}}
let out=[];for(let lo of [2015,2016,2017,2018,2019,2020]){let hi=lo===2020?2022:lo+1,tr=cases.filter(x=>x.d<Date.UTC(lo,0,1)),te=cases.filter(x=>x.d>=Date.UTC(lo,0,1)&&x.d<Date.UTC(hi,0,1));let {ps,groups}=fit(tr,te),y=te.map(x=>x.y),ix=y.map((_,i)=>i),dec=ps.map(p=>p.map(v=>+(v>.5)));let r=rng(20261228+lo);
function ba(v,ii){let n=[0,0],k=[0,0];for(let i of ii){n[y[i]]++;k[y[i]]+=v[i]}return(k[0]/n[0]+k[1]/n[1])/2}
let boots=Array.from({length:1000},()=>{let ii=[];while(ii.length<y.length){let k=Math.floor(r()*y.length);for(let z=0;z<30&&ii.length<y.length;z++)ii.push((k+z)%y.length)}return ii});
let results=names.map((name,j)=>{let ok=dec[j].map((v,i)=>+(v===y[i]));function cmp(b){let diff=ok.map((v,i)=>v-+(dec[b][i]===y[i])),bt=boots.map(ii=>ba(diff,ii)).filter(Number.isFinite).sort((a,b)=>a-b);return {delta:ba(diff,ix),raw_delta:sum(diff)/diff.length,lower:bt[Math.floor(bt.length*.05)],repairs:[0,1].map(k=>diff.filter((v,i)=>v===1&&y[i]===k).length),harms:[0,1].map(k=>diff.filter((v,i)=>v===-1&&y[i]===k).length),flips:dec[j].filter((v,i)=>v!==dec[b][i]).length}}return {name,causal:j<8,ba:ba(ok,ix),balanced_nll:ba(ps[j].map((p,i)=>-Math.log(y[i]?p:1-p)),ix),vsLast:cmp(0),vsDirect:cmp(j>=4&&j<8?j-4:0),vsMixLast:cmp(4)}});
out.push({lo,hi,n:y.length,train:tr.length,train_group_counts:[0,1,2].map(g=>tr.filter(x=>x.g===g).length),group_counts:[0,1,2].map(g=>te.filter(x=>x.g===g).length),group_predictions:groups.map((p,j)=>({name:names[j+4],top1:sum(p.map((v,i)=>+(v.indexOf(Math.max(...v))===te[i].g)))/te.length,balanced_target_nll:ba(p.map((v,i)=>-Math.log(v[te[i].g])),ix)})),results})}
return {fixtures,windows:out}
}
if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(run(require("fs").readFileSync(process.argv[2],"utf8")),null,2));
