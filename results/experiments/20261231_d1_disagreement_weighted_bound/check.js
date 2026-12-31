function run(raw){
const A=(x,m)=>{if(!x)throw Error(m)},eq=(x,y)=>JSON.stringify(x)===JSON.stringify(y);
let hash=0xcbf29ce484222325n;for(let i=0;i<raw.length;i++)hash=((hash^BigInt(raw.charCodeAt(i)))*0x100000001b3n)&0xffffffffffffffffn;A(hash.toString(16)==="8bc16902c74ab2e0","hash");
const rows=raw.trimEnd().split("\n").slice(1).map(l=>{let a=l.split(",");return {d:Date.parse(a[0].replace(" ","T")),o:Math.round(Number(a[1])*100),h:Math.round(Number(a[2])*100),l:Math.round(Number(a[3])*100),c:Math.round(Number(a[4])*100)}});
A(rows.length===3653&&rows[0].d===Date.UTC(2012,0,1)&&rows.at(-1).d===Date.UTC(2021,11,31),"dates");A(rows.every((r,i)=>Number.isSafeInteger(r.c)&&r.c>0&&(!i||r.d-rows[i-1].d===86400000)),"grid");
const sum=x=>x.reduce((a,b)=>a+b,0),ret=(rs,i)=>{let diff=rs[i].c-rs[i-1].c,q=Math.round(Math.abs(diff)*1e6/rs[i-1].c);return Math.sign(diff)*Math.max(diff===0?0:1,q)};

const names=["LAST","COUNT8","CAL-PICK","SIDE32","GLOBAL32","SHRINK32","BOUND32","BOUND32-LAG"],sizes=[2,18];
function feat(rs,i){let v=Array.from({length:8},(_,j)=>ret(rs,i-7+j)),s=+(v[7]>0),n=sum(v.map(x=>+(x>0)));return [s,9*s+n]}
let cases=[],prefix=0;for(let i=32;i<rows.length-1;i++){let v=feat(rows,i);A(v.every((x,j)=>Number.isInteger(x)&&x>=0&&x<sizes[j]),"code");if(i%31===0){A(eq(feat(rows.slice(0,i+1),i),v),"prefix");prefix++}cases.push({d:rows[i+1].d,y:+(rows[i+1].c>rows[i].c),v})}
function rng(seed){return()=>{seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return(seed>>>0)/4294967296}}
function fit(tr,j){let n=[0,0],c=Array.from({length:2},()=>Array(sizes[j]).fill(0));for(let z of tr){n[z.y]++;c[z.y][z.v[j]]++}A(c.every((a,y)=>sum(a)===n[y]),"mass");return {c,v:c[0].map((x,k)=>+((c[1][k]+4/sizes[j])/(n[1]+4)>(x+4/sizes[j])/(n[0]+4)))}}
const supported=(f,k)=>Math.min(f.c[0][k],f.c[1][k])>=5;

let windows=[];for(let lo=2015;lo<=2020;lo++){
 const hi=lo===2020?2022:lo+1,bound=Date.UTC(lo-1,0,1),start=Date.UTC(lo,0,1),end=Date.UTC(hi,0,1),tr=cases.filter(x=>x.d<bound),cal=cases.filter(x=>x.d>=bound&&x.d<start),te=cases.filter(x=>x.d>=start&&x.d<end);A(tr.at(-1).d<cal[0].d&&cal.at(-1).d<te[0].d,"split");
 let fitters=[fit(tr,0),fit(tr,1)],w=[0,1].map(y=>tr.length/(2*tr.filter(z=>z.y===y).length));
 const pred=z=>{let b=fitters[0].v[z.v[0]],a=fitters[1].v[z.v[1]];return [b,a]};
 let stats=[[],[]];for(const z of cal){let[b,a]=pred(z);if(b!==a)stats[b].push(w[z.y]*(+(a===z.y)- +(b===z.y)))}
 const frozen=stats.map(v=>sum(v)>0&&v.length>=5);
 function runGate(test,name){let hist=[[],[]],global=[],pending=[null,null],lag=name.endsWith("LAG"),maxW=Math.max(...w);
 function update(z){let[b,a]=pred(z);if(b===a)return;let v=w[z.y]*(+(a===z.y)- +(b===z.y));if(lag){let p=pending[b];pending[b]=v;if(p===null)return;v=p}hist[b].push(v/maxW);global.push(v/maxW);if(hist[b].length>32)hist[b].shift();if(global.length>32)global.shift()}
 for(let z of cal)update(z);
 let out=[];for(let z of test){let[b,a]=pred(z);let n=hist[b].length,m=n?sum(hist[b])/n:0,g=global.length?sum(global)/global.length:0,shr=(sum(hist[b])+8*g)/(n+8),margin=n?Math.sqrt(2*Math.log(10)/n):Infinity;let yes=name==="COUNT8"||name==="CAL-PICK"&&frozen[b]||name==="SIDE32"&&n>=5&&m>0||name==="GLOBAL32"&&global.length>=5&&g>0||name==="SHRINK32"&&n>=5&&shr>0||name.startsWith("BOUND")&&n>=5&&m>margin;out.push(b===a||name==="LAST"?b:yes?a:b);update(z)}
 return out}
 let y=te.map(z=>z.y),n=y.length,cls=[y.filter(x=>x===0).length,y.filter(x=>x===1).length],rd=rng(20261231+lo),ix=y.map((_,i)=>i),boots=Array.from({length:1000},()=>{let ii=[];while(ii.length<n){let k=Math.floor(rd()*n);for(let j=0;j<30&&ii.length<n;j++)ii.push((k+j)%n)}let ns=[0,0],a=new Float64Array(n);for(let i of ii){a[i]++;ns[y[i]]++}A(ns.every(x=>x>0),"nonexistent class");for(let i=0;i<n;i++)a[i]/=2*ns[y[i]];return a});
 const ba=d=>d.reduce((a,x,i)=>a+x/(2*cls[y[i]]),0),score=d=>ba(d.map((v,i)=>+(v===y[i])));
 function lower(dd){return boots.map(w=>dd.reduce((s,v,i)=>s+w[i]*v,0)).sort((a,b)=>a-b)[50]}
 function cmp(a,b){let dd=a.map((v,i)=>+(v===y[i])- +(b[i]===y[i]));return{delta:ba(dd),lower:lower(dd),repairs:dd.filter(x=>x===1).length,harms:dd.filter(x=>x===-1).length,flips:dd.filter(x=>x!==0).length}}
 let ps=names.map(name=>runGate(te,name)),result=names.map((name,j)=>{A(eq(runGate(te.slice(0,25),name),ps[j].slice(0,25)),"truncation");A(runGate([{...te[0],y:1-te[0].y}],name)[0]===ps[j][0],"current label");let p=ps[j],r={name,ba:score(p),absoluteLower:lower(p.map((v,i)=>+(v===y[i]))),vsLast:cmp(p,ps[0]),vsCount:cmp(p,ps[1])};if(j>=3)r.vsCal=cmp(p,ps[2]);if(j>=4)r.vsSide=cmp(p,ps[3]);if(j===7)r.vsActual=cmp(p,ps[6]);return r});
 windows.push({lo,hi,n,train:tr.length,cal:cal.length,calDisagreements:stats.map(x=>x.length),result})
}
return{prefix,windows}}
if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(run(require("fs").readFileSync(process.argv[2],"utf8")),null,2));
