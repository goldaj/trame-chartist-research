function run(raw){
const A=(x,m)=>{if(!x)throw Error(m)};let h=0xcbf29ce484222325n;for(let i=0;i<raw.length;i++)h=((h^BigInt(raw.charCodeAt(i)))*0x100000001b3n)&0xffffffffffffffffn;A(h.toString(16)==="8bc16902c74ab2e0","hash");
function cents(s){A(/^\d+(?:\.\d{1,2})?$/.test(s),"decimal");let [a,b=""]=s.split(".");return 100*Number(a)+Number((b+"00").slice(0,2))}
const rows=raw.trimEnd().split("\n").slice(1).map(l=>{let a=l.split(",");return {d:Date.parse(a[0].replace(" ","T")),o:cents(a[1]),h:cents(a[2]),l:cents(a[3]),c:cents(a[4]),v:Math.round(Number(a[5])*1e8)}});A(rows.length===3653&&rows[0].d===Date.UTC(2012,0,1)&&rows.at(-1).d===Date.UTC(2021,11,31),"dates");A(rows.every((r,i)=>Number.isSafeInteger(r.v)&&r.v>=0&&r.l>0&&r.l<=Math.min(r.o,r.c)&&Math.max(r.o,r.c)<=r.h&&(!i||r.d-rows[i-1].d===86400000)),"grid");

const sum=a=>a.reduce((x,y)=>x+y,0);function rng(seed){return()=>{seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return(seed>>>0)/4294967296}}

















const names=["LAST","COUNT","RANK","LAST-RANK","LOCAL-CENTER","JOINT-CENTER","LAST-LOCAL-CENTER","LAST-JOINT-CENTER","LAST-LOCAL-AGE","LAST-JOINT-AGE","LAST-LOCAL-ROT","LAST-LOCAL-LAG"],sizes=[2,18,25,50,25,25,50,50,18,18,50,50];
function band(p){return Math.min(2,Math.floor(3*p))}
function rank(v,a){return (a.filter(x=>x<v).length+.5*a.filter(x=>x===v).length)/a.length}
function state(w,joint){let s=w[0].map(x=>[...x]),age=[1,1],cuts=[0,0],total=0;for(let i=1;i<w.length;i++){let q=s.map((x,j)=>[Math.max(x[0],w[i][j][0]),Math.min(x[1],w[i][j][1])]),bad=q.map(x=>x[0]>x[1]);if(bad.some(Boolean))total++;for(let j=0;j<2;j++){if(bad[j]||(joint&&bad.some(Boolean))){s[j]=[...w[i][j]];age[j]=1;cuts[j]++}else{s[j]=q[j];age[j]++}}}return {s,age,cuts,total,center:5*(s[0][0]+s[0][1])+s[1][0]+s[1][1],ages:3*(age[0]===1?0:age[0]<=3?1:2)+(age[1]===1?0:age[1]<=3?1:2)}}
function word(i,rs){let a=[];for(let k=i-8;k<=i;k++){let x=rs[k],h=rs.slice(k-16,k);a.push([band(rank((x.h-x.l)/x.c,h.map(z=>(z.h-z.l)/z.c))),band(rank(x.v,h.map(z=>z.v)))])}return a.slice(1).map((x,i)=>x.map((v,j)=>[Math.min(a[i][j],v),Math.max(a[i][j],v)]))}
function f(i,rs){let a=Array.from({length:8},(_,k)=>+(rs[i-7+k].c>rs[i-8+k].c)),last=a[7],w=word(i,rs),l=state(w,false),j=state(w,true),rot=state(w.map((x,k)=>[x[0],w[(k+1)%8][1]]),false),lag=state(word(i-7,rs),false),r=5*(w[7][0][0]+w[7][0][1])+w[7][1][0]+w[7][1][1];return {k:[last,9*last+sum(a),r,25*last+r,l.center,j.center,25*last+l.center,25*last+j.center,9*last+l.ages,9*last+j.ages,25*last+rot.center,25*last+lag.center],l,j}}
let int=[];for(let a=0;a<3;a++)for(let b=a;b<3;b++)int.push([a,b]);let fixtures=0;for(let a of int)for(let b of int)for(let c of int)for(let d of int){let w=[[a,b],[c,d]],l=state(w,false),j=state(w,true);A(l.s.every(x=>x[0]<=x[1])&&j.s.every(x=>x[0]<=x[1]),"interval");A(l.age.every((x,k)=>x>=j.age[k]),"two instants");fixtures++}const z=state([[[0,0],[0,0]],[[0,1],[1,1]],[[1,1],[0,1]]],false),y=state([[[0,0],[0,0]],[[0,1],[1,1]],[[1,1],[0,1]]],true);A(z.total===2&&y.total===1,"asynchrony");fixtures++;
let cases=[],prefix=0;for(let i=32;i<rows.length-1;i++){let {k,l,j}=f(i,rows);A(k.every((v,p)=>v>=0&&v<sizes[p]),"alphabet");if(i%31===0){A(JSON.stringify(f(i,rows))===JSON.stringify(f(i,rows.slice(0,i+1))),"prefix");prefix++}cases.push({d:rows[i+1].d,y:+(rows[i+1].c>rows[i].c),k,l,j})}
function fit(tr){return sizes.map((sz,j)=>{let a=Array.from({length:2},()=>Array(sz).fill(0)),n=[0,0];for(let z of tr){a[z.y][z.k[j]]++;n[z.y]++}return Array.from({length:sz},(_,k)=>{let u=(a[0][k]+4/sz)/(n[0]+4),v=(a[1][k]+4/sz)/(n[1]+4);return v/(u+v)})})}


let windows=[];for(let lo=2015;lo<=2020;lo++){let hi=lo===2020?2022:lo+1,bound=Date.UTC(lo-1,0,1),start=Date.UTC(lo,0,1),end=Date.UTC(hi,0,1),tr=cases.filter(x=>x.d<bound),cal=cases.filter(x=>x.d>=bound&&x.d<start),te=cases.filter(x=>x.d>=start&&x.d<end),fit0=fit(tr);A(tr.at(-1).d<cal[0].d&&cal.at(-1).d<te[0].d,"split");
let all=names.map((_,j)=>te.map(z=>+(fit0[j][z.k[j]]>.5))),active=all.map(d=>d.filter((x,i)=>x!==all[0][i]).length);
let y=te.map(z=>z.y),ix=y.map((_,i)=>i),rd=rng(20261229+lo);let boots=Array.from({length:1000},()=>{let ii=[];while(ii.length<y.length){let k=Math.floor(rd()*y.length);for(let j=0;j<30&&ii.length<y.length;j++)ii.push((k+j)%y.length)}return ii});
function ba(v,ii){let n=[0,0],k=[0,0];for(let i of ii){n[y[i]]++;k[y[i]]+=v[i]}return(k[0]/n[0]+k[1]/n[1])/2}
const results=all.map((d,j)=>{let ok=d.map((v,i)=>+(v===y[i]));function compare(b){let diff=ok.map((v,i)=>v-+(all[b][i]===y[i])),bt=boots.map(ii=>ba(diff,ii)).filter(Number.isFinite).sort((a,b)=>a-b);return{delta:ba(diff,ix),lower:bt[Math.floor(bt.length*.05)],repairs:diff.filter(v=>v===1).length,harms:diff.filter(v=>v===-1).length,flips:d.filter((v,i)=>v!==all[b][i]).length}}return{name:names[j],ba:ba(ok,ix),active:active[j],vsLAST:compare(0),vsCOUNT:compare(1),vsJOINT:compare(7),vsRANK:compare(3),vsROT:compare(10),vsLAG:compare(11)}});
let base=all[0].map((v,i)=>+(v===y[i])),oracle=ba(base.map((v,i)=>+(v||all.slice(1,10).some(d=>d[i]===y[i]))),ix);
windows.push({lo,hi,n:y.length,train:tr.length,unused:cal.length,diffCenter:te.filter(z=>z.l.center!==z.j.center).length,diffAge:te.filter(z=>z.l.ages!==z.j.ages).length,localCuts:sum(te.map(z=>z.l.total)),jointCuts:sum(te.map(z=>z.j.total)),localAxisCuts:sum(te.map(z=>sum(z.l.cuts))),jointAxisCuts:sum(te.map(z=>sum(z.j.cuts))),results,oracle})}
return{origins:cases.length,fixtures,prefix,windows}}
if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(run(require("fs").readFileSync(process.argv[2],"utf8")),null,2));
