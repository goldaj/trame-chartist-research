function run(raw){
const A=(x,m)=>{if(!x)throw Error(m)};let h=0xcbf29ce484222325n;for(let i=0;i<raw.length;i++)h=((h^BigInt(raw.charCodeAt(i)))*0x100000001b3n)&0xffffffffffffffffn;A(h.toString(16)==="8bc16902c74ab2e0","hash");
function cents(s){A(/^\d+(?:\.\d{1,2})?$/.test(s),"decimal");let [a,b=""]=s.split(".");return 100*Number(a)+Number((b+"00").slice(0,2))}
const rows=raw.trimEnd().split("\n").slice(1).map(l=>{let a=l.split(",");return {d:Date.parse(a[0].replace(" ","T")),o:cents(a[1]),h:cents(a[2]),l:cents(a[3]),c:cents(a[4]),v:Math.round(Number(a[5])*1e8)}});A(rows.length===3653&&rows[0].d===Date.UTC(2012,0,1)&&rows.at(-1).d===Date.UTC(2021,11,31),"dates");A(rows.every((r,i)=>Number.isSafeInteger(r.v)&&r.v>=0&&r.l>0&&r.l<=Math.min(r.o,r.c)&&Math.max(r.o,r.c)<=r.h&&(!i||r.d-rows[i-1].d===86400000)),"grid");

const sum=a=>a.reduce((x,y)=>x+y,0);function rng(seed){return()=>{seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return(seed>>>0)/4294967296}}













const names=["LAST","COUNT8","STATIC","ERR1","ERR8","STREAK","DELAY","STATIC-BAL","ERR1-BAL","ERR8-BAL","STREAK-BAL","DELAY-BAL"],sizes=[2,18,2,4,18,10,18];
function decode(p,e){let streak=0;for(let i=e.length-1;i>=0&&e[i];i--)streak=Math.min(4,streak+1);return[p,2*p+e.at(-1),9*p+sum(e.slice(-8)),5*p+streak,9*p+sum(e.slice(-9,-1))]}
function bal(p,c0,c1,n0,n1,k){let u=(c0*k+4)*(n1+4),v=(c1*k+4)*(n0+4);let direct=v>u?1:v<u?0:p;let flip=p?u>v:v>u;A(direct===(p^+flip),"balanced equivalence");return direct}
let balanceFixtures=0;for(let p of [0,1])for(let n0=0;n0<=8;n0++)for(let n1=0;n1<=8;n1++)for(let a=0;a<=n0;a++)for(let b=0;b<=n1;b++)for(let k of [2,4,10,18]){bal(p,a,b,n0,n1,k);balanceFixtures++}
let fixtures=0;for(let k=0;k<512;k++)for(let p=0;p<2;p++){let e=Array.from({length:9},(_,i)=>(k>>i)&1),z=decode(p,e);A(z.every((v,j)=>v>=0&&v<sizes[j+2]),"alphabet");A(z[2]%9===sum(e.slice(-8))&&z[4]%9===sum(e.slice(0,8)),"clock");fixtures++}
const x=rows.slice(1).map((r,i)=>+(r.c>rows[i].c));
const cases=[];for(let t=8;t<rows.length-1;t++){let s=x[t-1],n=sum(x.slice(t-8,t));cases.push({s,ct:9*s+n,y:x[t],d:rows[t+1].d})}
let out=[];
for(let lo=2015;lo<=2020;lo++){
 const hi=lo===2020?2022:lo+1,bound=Date.UTC(lo-1,0,1),start=Date.UTC(lo,0,1),end=Date.UTC(hi,0,1);
 let tr=cases.filter(x=>x.d<bound),rules=Array.from({length:2},(_,j)=>{let size=j?18:2,a=Array.from({length:2},()=>Array(size).fill(0)),n=[0,0];for(let z of tr){a[z.y][j?z.ct:z.s]++;n[z.y]++}return Array.from({length:size},(_,k)=>{let u=(a[0][k]+4/size)/(n[0]+4),v=(a[1][k]+4/size)/(n[1]+4);return +(v>u)})});
 let err=[],rr=[];for(let i=0;i<cases.length;i++){let c=cases[i];let a=rules[0][c.s],p=rules[1][c.ct];if(c.d>=bound){if(err.length>=9){let k=decode(p,err);if(i%97===0)A(JSON.stringify(decode(p,err.slice(-9)))===JSON.stringify(k),"prefix");rr.push({d:c.d,y:c.y,a,p,k})}err.push(+(p!==c.y))}}
 let rtr=rr.filter(c=>c.d<start),te=rr.filter(c=>c.d>=start&&c.d<end);let corrections=sizes.slice(2).map((s,j)=>{let n=Array(s).fill(0),e=Array(s).fill(0);for(let z of rtr){n[z.k[j]]++;e[z.k[j]]+=+(z.p!==z.y)}return n.map((v,k)=>(e[k]+2)/(v+4)>.5)});
 let balanced=sizes.slice(2).map((s,j)=>{let a=Array.from({length:2},()=>Array(s).fill(0)),n=[0,0];for(let z of rtr){a[z.y][z.k[j]]++;n[z.y]++}return Array.from({length:s},(_,k)=>bal(+(k>=s/2),a[0][k],a[1][k],n[0],n[1],s))});
 let y=te.map(z=>z.y),ix=y.map((_,i)=>i),rd=rng(20261229+lo),all=[te.map(z=>z.a),te.map(z=>z.p),...corrections.map((c,j)=>te.map(z=>z.p^+c[z.k[j]])),...balanced.map((c,j)=>te.map(z=>c[z.k[j]]))];
 let boots=Array.from({length:1000},()=>{let ii=[];while(ii.length<y.length){let k=Math.floor(rd()*y.length);for(let j=0;j<30&&ii.length<y.length;j++)ii.push((k+j)%y.length)}return ii});
 function ba(v,ii){let n=[0,0],k=[0,0];for(let i of ii){n[y[i]]++;k[y[i]]+=v[i]}return(k[0]/n[0]+k[1]/n[1])/2}
 const results=all.map((d,j)=>{const ok=d.map((v,i)=>+(v===y[i]));function compare(b){let diff=ok.map((v,i)=>v-+(all[b][i]===y[i])),bt=boots.map(ii=>ba(diff,ii)).filter(Number.isFinite).sort((a,b)=>a-b);return{delta:ba(diff,ix),lower:bt[Math.floor(bt.length*.05)],repairs:diff.filter(v=>v===1).length,harms:diff.filter(v=>v===-1).length,flips:d.filter((v,i)=>v!==all[b][i]).length}}return{name:names[j],ba:ba(ok,ix),vsLAST:compare(0),vsCOUNT:compare(1),vsSTATIC:compare(2),vsRAW:compare(j>=7?j-5:j),vsBALSTATIC:compare(7)}});
 out.push({lo,hi,n:y.length,baseTrain:tr.length,routerTrain:rtr.length,classes:[0,1].map(k=>y.filter(v=>v===k).length),results});
}
return {fixtures,balanceFixtures,windows:out}}
if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(run(require("fs").readFileSync(process.argv[2],"utf8")),null,2));