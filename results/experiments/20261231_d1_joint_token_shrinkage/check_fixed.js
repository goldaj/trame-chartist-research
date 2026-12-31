function run(raw){
const A=(x,m)=>{if(!x)throw Error(m)},eq=(x,y)=>JSON.stringify(x)===JSON.stringify(y);
let hash=0xcbf29ce484222325n;for(let i=0;i<raw.length;i++)hash=((hash^BigInt(raw.charCodeAt(i)))*0x100000001b3n)&0xffffffffffffffffn;A(hash.toString(16)==="8bc16902c74ab2e0","hash");
const rows=raw.trimEnd().split("\n").slice(1).map(l=>{let a=l.split(",");return {d:Date.parse(a[0].replace(" ","T")),o:Math.round(Number(a[1])*100),h:Math.round(Number(a[2])*100),l:Math.round(Number(a[3])*100),c:Math.round(Number(a[4])*100)}});
A(rows.length===3653&&rows[0].d===Date.UTC(2012,0,1)&&rows.at(-1).d===Date.UTC(2021,11,31),"dates");A(rows.every((r,i)=>Number.isSafeInteger(r.c)&&r.c>0&&(!i||r.d-rows[i-1].d===86400000)),"grid");
const sum=x=>x.reduce((a,b)=>a+b,0),ret=(rs,i)=>{let diff=rs[i].c-rs[i-1].c,q=Math.round(Math.abs(diff)*1e6/rs[i-1].c);return Math.sign(diff)*Math.max(diff===0?0:1,q)};
const names=["FACT","SHR25","SHR50","JOINT"],weights=[0,.25,.5,1],policies=["FROZEN","ONLINE","ROLL30"];
let cases=[],prefix=0;for(let i=32;i<rows.length-1;i++){let v=[i-2,i-1,i].map(k=>Math.abs(ret(rows,k)));if(i%31===0){A(eq(v,[i-2,i-1,i].map(k=>Math.abs(ret(rows.slice(0,i+1),k)))),"prefix");prefix++}cases.push({d:rows[i+1].d,y:+(rows[i+1].c>rows[i].c),s:+(rows[i].c>rows[i-1].c),a:Math.abs(ret(rows,i+1)),v})}
function rng(seed){return()=>{seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return(seed>>>0)/4294967296}}
let windows=[];
for(let lo=2015;lo<=2020;lo++){
 const hi=lo===2020?2022:lo+1,bound=Date.UTC(lo-1,0,1),start=Date.UTC(lo,0,1),end=Date.UTC(hi,0,1),tr=cases.filter(x=>x.d<bound),cal=cases.filter(x=>x.d>=bound&&x.d<start),te=cases.filter(x=>x.d>=start&&x.d<end);A(tr.at(-1).d<cal[0].d&&cal.at(-1).d<te[0].d,"split");
 let vals=tr.map(x=>x.a).sort((a,b)=>a-b),cuts=[1,2,3,4].map(k=>vals[Math.floor(vals.length*k/5)]),med=vals[Math.floor(vals.length/2)];A(new Set(cuts).size===4,"cuts");
 const encode=z=>[sum(z.v.map(x=>+(x>med))),sum(cuts.map(x=>+(z.a>=x)))];
 let cs=Array.from({length:2},()=>[0,0]);for(let z of tr)cs[z.y][z.s]++;
 let d=cs[0].map((x,k)=>+((cs[1][k]+2)/(sum(cs[1])+4)>(x+2)/(sum(cs[0])+4)));
 let y=te.map(z=>encode(z)[1]),sy=te.map(z=>z.y),pr=te.map(z=>d[z.s]),n=te.length;
 function predict(history,test,policy){let roll=policy==="ROLL30",up=policy!=="FROZEN",hist=roll?history.slice(-30):history.slice(),cm=Array.from({length:4},()=>Array(10).fill(0));let en=z=>{let [k,y]=encode(z);return [k,z.y*5+y]};for(let z of hist){let [k,y]=en(z);cm[k][y]++}let out=[];for(let z of test){let [k,y]=en(z),t=sum(cm[k]);out.push(cm[k].map(x=>(x+.5)/(t+5)));if(up){cm[k][y]++;hist.push(z);if(roll&&hist.length>30){let [kk,yy]=en(hist.shift());cm[kk][yy]--}}A(cm.every(x=>x.every(v=>v>=0)),"mass")}return out}
 const rd=rng(20261230+lo),ix=Array.from({length:1000},()=>{let a=[];while(a.length<n){let k=Math.floor(rd()*n);for(let j=0;j<30&&a.length<n;j++)a.push((k+j)%n)}return a});
 const gain=(a,b)=>{let diff=a.map((v,i)=>v-b[i]);return {gain:sum(diff)/n,lower:ix.map(v=>sum(v.map(i=>diff[i]))/n).sort((a,b)=>a-b)[50],R:diff.filter(x=>x===1).length,D:diff.filter(x=>x===-1).length}};
 let history=tr.concat(cal),scores=[],prior=(sum(history.map(z=>z.y))+1)/(history.length+2),BA=v=>.5*sum([0,1].map(k=>sum(v.map((x,i)=>+(x===sy[i]&&sy[i]===k)))/sy.filter(x=>x===k).length));
 for(let policy of policies){let p=predict(history,te,policy);A(eq(p.slice(0,25),predict(history,te.slice(0,25),policy)),"prefix decisions");A(eq(p[0],predict(history,[{...te[0],a:te[0].a+1000000,y:1-te[0].y}],policy)[0]),"current label");let baseToken,baseLog,baseDir;
 for(let j=0;j<weights.length;j++){let w=weights[j],q=p.map(x=>{let a=x.slice(0,5).map((v,i)=>v+x[i+5]),s=[sum(x.slice(0,5)),sum(x.slice(5))];let z=x.map((v,i)=>(1-w)*s[Math.floor(i/5)]*a[i%5]+w*v);A(Math.abs(sum(z)-1)<1e-12&&z.every(v=>v>0),"prob");A(a.every((v,i)=>Math.abs(v-z[i]-z[i+5])<1e-12)&&Math.abs(s[1]-sum(z.slice(5)))<1e-12,"marginals");return z});let tok=q.map((x,i)=>+(x.findIndex(v=>v>=Math.max(...x)-1e-12)===sy[i]*5+y[i])),log=q.map((x,i)=>-Math.log(x[sy[i]*5+y[i]])),dire=q.map(x=>+(sum(x.slice(5))>prior+1e-12));let r={policy,name:names[j],jointExact:sum(tok)/n,jointLogloss:sum(log)/n,directionBA:BA(dire),fixedLAST:BA(pr)};
 if(j===0){baseToken=tok;baseLog=log;baseDir=dire}else{A(eq(dire,baseDir),"equal marginal decisions");r.tokenGain=gain(tok,baseToken);r.logGain=gain(baseLog,log)}scores.push(r)}
 }windows.push({lo,hi,n,train:tr.length,cal:cal.length,results:scores})
}
return {prefix,windows}}
if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(run(require("fs").readFileSync(process.argv[2],"utf8")),null,2));
