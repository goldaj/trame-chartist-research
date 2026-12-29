function run(raw){
const A=(x,m)=>{if(!x)throw Error(m)};let h=0xcbf29ce484222325n;for(let i=0;i<raw.length;i++)h=((h^BigInt(raw.charCodeAt(i)))*0x100000001b3n)&0xffffffffffffffffn;A(h.toString(16)==="8bc16902c74ab2e0","hash");
function cents(s){A(/^\d+(?:\.\d{1,2})?$/.test(s),"decimal");let [a,b=""]=s.split(".");return 100*Number(a)+Number((b+"00").slice(0,2))}
const rows=raw.trimEnd().split("\n").slice(1).map(l=>{let a=l.split(",");return {d:Date.parse(a[0].replace(" ","T")),o:cents(a[1]),h:cents(a[2]),l:cents(a[3]),c:cents(a[4]),v:Math.round(Number(a[5])*1e8)}});A(rows.length===3653&&rows[0].d===Date.UTC(2012,0,1)&&rows.at(-1).d===Date.UTC(2021,11,31),"dates");A(rows.every((r,i)=>Number.isSafeInteger(r.v)&&r.v>=0&&r.l>0&&r.l<=Math.min(r.o,r.c)&&Math.max(r.o,r.c)<=r.h&&(!i||r.d-rows[i-1].d===86400000)),"grid");

const sum=a=>a.reduce((x,y)=>x+y,0);function rng(seed){return()=>{seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return(seed>>>0)/4294967296}}














const names=["LAST","COUNT8","ABS-RANK","DOMINANT","BALANCE","TOP-TWO-SIGN","WEIGHTED","RUN-RANK","ABS-RANK-LAG","DOMINANT-LAG"];
const sizes=[2,18,6,12,6,12,6,12,6,12];
function feature(i,rs){
 let s=+(rs[i].c>rs[i-1].c),count=0;for(let j=i-7;j<=i;j++)count+=+(rs[j].c>rs[j-1].c);
 function magnitude(j){return [BigInt(Math.abs(rs[j].c-rs[j-1].c)),BigInt(rs[j-1].c)]}
 function cmp(a,b){let d=a[0]*b[1]-b[0]*a[1];return d<0n?-1:d>0n?1:0}
 function rank(j){let a=magnitude(j),n=0;for(let k=j-18;k<j;k++)n+=+(cmp(magnitude(k),a)<0);return n<6?0:n<12?1:2}
 function dominant(j){let best=j;for(let k=j-7;k<j;k++)if(cmp(magnitude(k),magnitude(best))>0)best=k;
 let dir=+(rs[best].c>rs[best-1].c),age=j-best<2?0:j-best<5?1:2;return 6*+(rs[j].c>rs[j-1].c)+3*dir+age}
 let pos=0,neg=0,w=0;for(let j=i-7;j<=i;j++){let v=(rs[j].c-rs[j-1].c)/rs[j-1].c;if(v>0)pos+=v;else neg-=v;w+=(j-i+8)*Math.sign(v)}
 let extremes=Array.from({length:8},(_,k)=>i-k).sort((a,b)=>cmp(magnitude(b),magnitude(a))||b-a);let e1=extremes[0],e2=extremes[1],extreme=3*+(rs[e1].c>rs[e1-1].c)+ +(rs[e2].c>rs[e2-1].c);let bal=pos>neg?2:pos<neg?0:1,weight=w>0?2:w<0?0:1,run=1;for(let j=i-1;j>=i-7;j--){if(+(rs[j].c>rs[j-1].c)!==s)break;run++}
 let rr=run===1?0:run<=3?1:run<=5?2:3;
 return [s,9*s+count,3*s+rank(i),dominant(i),3*s+bal,extreme+6*s,3*s+weight,4*s+rr,3*s+rank(i-1),dominant(i-1)%6+6*s]
}
let cases=[];for(let i=20;i<rows.length-1;i++){let k=feature(i,rows);A(k.every((v,j)=>Number.isInteger(v)&&v>=0&&v<sizes[j]),"alphabet");if(i%31===0)A(JSON.stringify(k)===JSON.stringify(feature(i,rows.slice(0,i+1))),"prefix");cases.push({d:rows[i+1].d,y:+(rows[i+1].c>rows[i].c),k})}
function fit(tr){return sizes.map((sz,j)=>{let a=Array.from({length:2},()=>Array(sz).fill(0)),n=[0,0];for(let z of tr){a[z.y][z.k[j]]++;n[z.y]++}return Array.from({length:sz},(_,k)=>{let u=(a[0][k]+4/sz)/(n[0]+4),v=(a[1][k]+4/sz)/(n[1]+4);return v/(u+v)})})}


function state(i){let z=[];for(let j=i-7;j<=i;j++)z.push((rows[j].c-rows[j-1].c)/rows[j-1].c);let mean=sum(z)/8,vol=Math.sqrt(sum(z.map(v=>v*v))/8),disp=Math.sqrt(sum(z.map(v=>(v-mean)**2))/8),dom=Math.max(...z.map(Math.abs))/(sum(z.map(Math.abs))||1);return [vol,disp,dom,Math.abs(mean)]}
const byDate=new Map();for(let i=20;i<rows.length-1;i++){byDate.set(rows[i+1].d,i)}
const states=rows.map((_,i)=>i>=8?state(i):null),roll=states.map((s,i)=>i>=373?s.map((v,j)=>+(v<=states.slice(i-365,i).map(z=>z[j]).sort((a,b)=>a-b)[121])):null);
let out=[];
for(let lo=2015;lo<=2020;lo++){let hi=lo===2020?2022:lo+1,bound=Date.UTC(lo-1,0,1),start=Date.UTC(lo,0,1),end=Date.UTC(hi,0,1);let tr=cases.filter(x=>x.d<bound),cal=cases.filter(x=>x.d>=bound&&x.d<start),f=fit(tr),te=cases.filter(x=>x.d>=start&&x.d<end);let y=te.map(z=>z.y),ix=y.map((_,i)=>i),rd=rng(20261229+lo);
let base=te.map(z=>+(f[0][z.k[0]]>.5)),alt=te.map(z=>+(f[1][z.k[1]]>.5));let all=[base,alt],names2=["LAST","COUNT8"];let calstates=cal.map(z=>state(byDate.get(z.d))),qs=[0,1,2,3].map(j=>{let v=calstates.map(s=>s[j]).sort((a,b)=>a-b);return v[Math.floor(v.length/3)]});
let covers={};
function add(name,mask){names2.push(name);all.push(te.map((_,i)=>mask[i]?alt[i]:base[i]));covers[name]=sum(mask)}
for(let j=0;j<4;j++){let label=["VOL","DISP","DOM","DRIFT"][j];for(let delay of [0,7,14,28]){let mask=te.map(z=>+(state(byDate.get(z.d)-delay)[j]<=qs[j]));add(label+(delay?"-LAG"+delay:""),mask)}}
add("CALENDAR",te.map(z=>+(Math.floor(z.d/86400000)%3===0)));
for(let j=0;j<4;j++){let label=["VOL","DISP","DOM","DRIFT"][j];for(let delay of [0,7,14,28]){let mask=te.map(z=>roll[byDate.get(z.d)-delay][j]);add(label+"-ROLL"+(delay?"-LAG"+delay:""),mask)}}
let boots=Array.from({length:1000},()=>{let ii=[];while(ii.length<y.length){let k=Math.floor(rd()*y.length);for(let j=0;j<30&&ii.length<y.length;j++)ii.push((k+j)%y.length)}return ii});
function ba(v,ii){let n=[0,0],k=[0,0];for(let i of ii){n[y[i]]++;k[y[i]]+=v[i]}return(k[0]/n[0]+k[1]/n[1])/2}
const results=all.map((d,j)=>{const ok=d.map((v,i)=>+(v===y[i]));function compare(b){let diff=ok.map((v,i)=>v-+(all[b][i]===y[i])),bt=boots.map(ii=>ba(diff,ii)).filter(Number.isFinite).sort((a,b)=>a-b);return{delta:ba(diff,ix),lower:bt[Math.floor(bt.length*.05)],repairs:diff.filter(v=>v===1).length,harms:diff.filter(v=>v===-1).length,flips:d.filter((v,i)=>v!==all[b][i]).length}}return{name:names2[j],ba:ba(ok,ix),coverage:covers[names2[j]]??y.length,vsLAST:compare(0),vsCOUNT:compare(1)}});
out.push({lo,hi,n:y.length,train:tr.length,cal:cal.length,results})}return {origins:cases.length,windows:out}}
if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(run(require("fs").readFileSync(process.argv[2],"utf8")),null,2));