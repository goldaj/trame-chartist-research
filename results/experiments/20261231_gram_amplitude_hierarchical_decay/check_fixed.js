function run(raw){
const A=(x,m)=>{if(!x)throw Error(m)},eq=(x,y)=>JSON.stringify(x)===JSON.stringify(y);
let hash=0xcbf29ce484222325n;for(let i=0;i<raw.length;i++)hash=((hash^BigInt(raw.charCodeAt(i)))*0x100000001b3n)&0xffffffffffffffffn;A(hash.toString(16)==="8bc16902c74ab2e0","hash");
const rows=raw.trimEnd().split("\n").slice(1).map(l=>{let a=l.split(",");return {d:Date.parse(a[0].replace(" ","T")),o:Math.round(Number(a[1])*100),h:Math.round(Number(a[2])*100),l:Math.round(Number(a[3])*100),c:Math.round(Number(a[4])*100)}});
A(rows.length===3653&&rows[0].d===Date.UTC(2012,0,1)&&rows.at(-1).d===Date.UTC(2021,11,31),"dates");A(rows.every((r,i)=>Number.isSafeInteger(r.c)&&r.c>0&&(!i||r.d-rows[i-1].d===86400000)),"grid");
const sum=x=>x.reduce((a,b)=>a+b,0),ret=(rs,i)=>{let diff=rs[i].c-rs[i-1].c,q=Math.round(Math.abs(diff)*1e6/rs[i-1].c);return Math.sign(diff)*Math.max(diff===0?0:1,q)};
const names=[30,90].flatMap(N=>["FREQ","CTX","SHR5","SHR20"].map(c=>c+"-DECAY"+N));
const smooth=(row,global,tau)=>row.map((x,i)=>(x+.5+tau*global[i])/(sum(row)+2.5+tau));
let rr=[1,2,3,4,5],gg=[.1,.2,.3,.2,.2];A(eq(smooth(rr,gg,0),rr.map(x=>(x+.5)/17.5)),"tau zero");A(Math.abs(sum(smooth([0,0,0,0,0],gg,20))-1)<1e-12,"empty");A(smooth(rr,gg,5).every((v,i)=>v>=Math.min(gg[i],smooth(rr,gg,0)[i])-1e-12&&v<=Math.max(gg[i],smooth(rr,gg,0)[i])+1e-12),"convex");
let cases=[],prefix=0;for(let i=32;i<rows.length-1;i++){let v=[i-2,i-1,i].map(k=>Math.abs(ret(rows,k)));if(i%31===0){A(eq(v,[i-2,i-1,i].map(k=>Math.abs(ret(rows.slice(0,i+1),k)))),"prefix");prefix++}cases.push({d:rows[i+1].d,y:+(rows[i+1].c>rows[i].c),s:+(rows[i].c>rows[i-1].c),a:Math.abs(ret(rows,i+1)),v})}
function rng(seed){return()=>{seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return(seed>>>0)/4294967296}}
let windows=[];
for(let lo=2015;lo<=2020;lo++){
 const hi=lo===2020?2022:lo+1,bound=Date.UTC(lo-1,0,1),start=Date.UTC(lo,0,1),end=Date.UTC(hi,0,1),tr=cases.filter(x=>x.d<bound),cal=cases.filter(x=>x.d>=bound&&x.d<start),te=cases.filter(x=>x.d>=start&&x.d<end);A(tr.at(-1).d<cal[0].d&&cal.at(-1).d<te[0].d,"split");
 let vals=tr.map(x=>x.a).sort((a,b)=>a-b),cuts=[1,2,3,4].map(k=>vals[Math.floor(vals.length*k/5)]),med=vals[Math.floor(vals.length/2)],quart=[1,2,3].map(k=>vals[Math.floor(vals.length*k/4)]);A(new Set(quart).size===3,"quart");A(new Set(cuts).size===4,"cuts");
 const encode=z=>[sum(z.v.map(x=>+(x>med))),sum(cuts.map(x=>+(z.a>=x)))];
 let cs=Array.from({length:2},()=>[0,0]);for(let z of tr)cs[z.y][z.s]++;
 let d=cs[0].map((x,k)=>+((cs[1][k]+2)/(sum(cs[1])+4)>(x+2)/(sum(cs[0])+4)));
 let y=te.map(z=>encode(z)[1]),sy=te.map(z=>z.y),pr=te.map(z=>d[z.s]),n=te.length;
 function predict(history,test,name){let ctx=!name.startsWith("FREQ"),roll=name.includes("ROLL"),N=+name.match(/\d+$/)[0],alpha=2/(N+1),hist=roll?history.slice(-N):history.slice(),cm=Array.from({length:ctx?4:1},()=>[0,0,0,0,0]);A((N===30||N===90)&&name.endsWith(String(N)),"memory budget");let en=z=>{let [k,y]=encode(z);if(name.startsWith("LASTQ"))k=sum(quart.map(x=>+(z.v[2]>=x)));if(name.startsWith("LAGQ"))k=sum(quart.map(x=>+(z.v[1]>=x)));return [ctx?k:0,y]};for(let z of hist){let [k,y]=en(z);if(!roll)cm=cm.map(x=>x.map(v=>v*(1-alpha)));cm[k][y]+=roll?1:alpha*N}if(!roll){let mul=N/sum(cm.flat());cm=cm.map(x=>x.map(v=>v*mul))}let out=[];for(let z of test){let [k,y]=en(z),t=sum(cm[k]);let tau=name.startsWith("SHR5")?5:name.startsWith("SHR20")?20:0;
let glob=Array.from({length:5},(_,i)=>(sum(cm.map(row=>row[i]))+.5)/(sum(cm.flat())+2.5));
out.push(smooth(cm[k],glob,tau));if(roll){cm[k][y]++;hist.push(z);if(hist.length>N){let [kk,yy]=en(hist.shift());cm[kk][yy]--}}else{cm=cm.map(x=>x.map(v=>v*(1-alpha)));cm[k][y]+=alpha*N}A(cm.every(x=>x.every(v=>v>=-1e-12))&&Math.abs(sum(cm.flat())-N)<1e-8,"mass")}return out}
 const rd=rng(20261230+lo),ix=Array.from({length:1000},()=>{let a=[];while(a.length<n){let k=Math.floor(rd()*n);for(let j=0;j<30&&a.length<n;j++)a.push((k+j)%n)}return a});
 const gain=(a,b)=>{let diff=a.map((v,i)=>v-b[i]);return {gain:sum(diff)/n,lower:ix.map(v=>sum(v.map(i=>diff[i]))/n).sort((a,b)=>a-b)[50]}};
 let history=tr.concat(cal),scores=[],probs=[],losses=[];for(let k=0;k<names.length;k++){let name=names[k],p=predict(history,te,name);A(p.every(x=>Math.abs(sum(x)-1)<1e-12&&x.every(y=>y>0)),"prob");A(eq(p.slice(0,25),predict(history,te.slice(0,25),name)),"prefix decisions");A(eq(p[0],predict(history,[{...te[0],a:te[0].a+1000000}],name)[0]),"current label");let loss=p.map((q,i)=>sum([0,1,2,3].map(k=>(sum(q.slice(0,k+1))- +(y[i]<=k))**2))/4),log=p.map((q,i)=>-Math.log(q[y[i]])),token=p.map((q,i)=>+(q.findIndex(v=>v>=Math.max(...q)-1e-12)===y[i])),ba=.5*[0,1].map(k=>sum(pr.map((v,i)=>+(v===sy[i]&&sy[i]===k)))/sy.filter(x=>x===k).length).reduce((a,b)=>a+b);let r={name,brier:sum(loss)/n,logloss:sum(log)/n,amplitudeExact:sum(token)/n,jointExact:sum(token.map((x,i)=>x*+(pr[i]===sy[i])))/n,directionBA:ba};if(k%4)r.vsFreq=gain(losses[k-k%4],loss);if(k%4>=2)r.vsContext=gain(losses[k-k%4+1],loss);if(k%4===3)r.vsShrink5=gain(losses[k-1],loss);probs.push(p);losses.push(loss);scores.push(r)}
 windows.push({lo,hi,n,train:tr.length,cal:cal.length,results:scores})
}
return {prefix,windows}}
if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(run(require("fs").readFileSync(process.argv[2],"utf8")),null,2));
