function run(raw){
const A=(x,m)=>{if(!x)throw Error(m)};let h=0xcbf29ce484222325n;for(let i=0;i<raw.length;i++)h=((h^BigInt(raw.charCodeAt(i)))*0x100000001b3n)&0xffffffffffffffffn;A(h.toString(16)==="8bc16902c74ab2e0","hash");
function cents(s){A(/^\d+(?:\.\d{1,2})?$/.test(s),"decimal");let [a,b=""]=s.split(".");return 100*Number(a)+Number((b+"00").slice(0,2))}
const rows=raw.trimEnd().split("\n").slice(1).map(l=>{let a=l.split(",");return {d:Date.parse(a[0].replace(" ","T")),o:cents(a[1]),h:cents(a[2]),l:cents(a[3]),c:cents(a[4]),v:Math.round(Number(a[5])*1e8)}});A(rows.length===3653&&rows[0].d===Date.UTC(2012,0,1)&&rows.at(-1).d===Date.UTC(2021,11,31),"dates");A(rows.every((r,i)=>Number.isSafeInteger(r.v)&&r.v>=0&&r.l>0&&r.l<=Math.min(r.o,r.c)&&Math.max(r.o,r.c)<=r.h&&(!i||r.d-rows[i-1].d===86400000)),"grid");

const sum=a=>a.reduce((x,y)=>x+y,0);function rng(seed){return()=>{seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return(seed>>>0)/4294967296}}




function content(w){let p=0,a=0;for(let v of w){p+=v;a+=p}let q=w.slice().sort((x,y)=>x-y),n=q.length,md=n%2?q[(n-1)/2]:q[n/2-1]+q[n/2];return 9*(Math.sign(p)+1)+3*(Math.sign(md)+1)+Math.sign(2*a-(n+1)*p)+1}


function perm(w){let p=[0,1,2];for(let x of w){if(x>0)[p[0],p[1]]=[p[1],p[0]];else if(x<0)[p[1],p[2]]=[p[2],p[1]]}return p}
function brute(w){return [0,1,2].map(j=>{let k=j;for(let i=w.length-1;i>=0;i--){let x=w[i];if(x>0&&k<2)k=1-k;else if(x<0&&k>0)k=3-k}return k})}
function ident(w){return String(perm(w))==="0,1,2"}

function path(w){let seen=new Set(["0,1,2"]),depth=0,returns=0,p=[0,1,2],sw=0,last=0,pa=0,pb=0;for(let x of w){if(x>0){[p[0],p[1]]=[p[1],p[0]];pa^=1}else if(x<0){[p[1],p[2]]=[p[2],p[1]];pb^=1}let k=String(p);seen.add(k);depth=Math.max(depth,+(p[0]>p[1])+(p[0]>p[2])+(p[1]>p[2]));returns+=+(k==="0,1,2");if(x){let s=Math.sign(x);sw+=+(last!==0&&last!==s);last=s}}return [seen.size-1,depth,Math.min(2,returns),sw,2*pa+pb]}
function parse(w){let word=[],out=[],events=[],closed=[],last=[0,0,0,0,0,0,0];for(let i=0;i<w.length;i++){word.push(w[i]);let n=word.length;if((n>=4&&ident(word))||n===8){last=[content(word),n,...path(word)];events.push(i);closed.push(word.slice());word=[]}out.push(last)}return {out,events,closed}}
let fixtures=0,checks=0,hist=new Map(),cm=new Map(),closedWords=0,distinctClosedPairs=new Set();function add(a,w){let k=w.length+":"+w.filter(x=>x>0).length+":"+w.filter(x=>x<0).length;if(!a.has(k))a.set(k,new Set());a.get(k).add(path(w)[0])}
for(let i=0;i<3**8;i++){let w=[],k=i;for(let j=0;j<8;j++){w.push(k%3-1);k=Math.floor(k/3)}let a=parse(w),b=parse(w.map(v=>-v));A(String(a.events)===String(b.events),"mirror");for(let j=1;j<=8;j++){let v=w.slice(0,j),p=path(v),q=path(v.map(x=>-x));A(String(perm(v))===String(brute(v)),"permutation");A(String(p.slice(0,4))===String(q.slice(0,4))&&q[4]===2*(p[4]%2)+Math.floor(p[4]/2),"path mirror");A(String(a.out[j-1])===String(parse(v).out.at(-1)),"prefix");add(hist,v);checks++}for(let w of a.closed){add(cm,w);closedWords++;let p=path(w);distinctClosedPairs.add(p[0]+":"+p[1])}fixtures++}
let histAmbiguous=[...hist.values()].filter(s=>s.size>1).length,closedAmbiguous=[...cm.values()].filter(s=>s.size>1).length;A(histAmbiguous>0,"histogram distinction");distinctClosedPairs=distinctClosedPairs.size;
let rr=rows.slice(1).map((z,i)=>z.c-rows[i].c),a=parse(rr),cases=[];for(let t=19;t<rows.length-1;t++){let i=t-1,x=+(rr[i]>0),p=a.out[i],lag=a.out[i-1];A(p[1]>=4&&p[1]<=8&&lag[1]>=4,"warmup");let k=5*x+p[1]-4;cases.push({k:[x,k,27*k+p[0],6*k+p[2],4*k+p[3],3*k+p[4],8*k+p[5],4*k+p[6],6*k+lag[2]],y:+(rows[t+1].c>rows[t].c),d:rows[t+1].d})}
let names=["LAST","AGE","CONTENT","OCC","DEPTH","RETURN","SWITCH","PARITY","OCC-LAG"],sizes=[2,10,270,60,40,30,80,40,60];
function fit(xs,j){let f=[0,1].map(y=>{let a=Array(sizes[j]).fill(4/sizes[j]);for(let x of xs)if(x.y===y)a[x.k[j]]++;let n=sum(a);return a.map(v=>v/n)});return f[1].map((v,i)=>v/(v+f[0][i]))}
let out=[];for(let lo of [2015,2016,2017,2018,2019,2020]){let hi=lo===2020?2022:lo+1,tr=cases.filter(x=>x.d<Date.UTC(lo,0,1)),te=cases.filter(x=>x.d>=Date.UTC(lo,0,1)&&x.d<Date.UTC(hi,0,1));let probs=names.map((_,j)=>{let p=fit(tr,j);return te.map(x=>p[x.k[j]])}),y=te.map(x=>x.y),ix=y.map((_,i)=>i),dec=probs.map(p=>p.map(v=>+(v>.5)));let r=rng(20261228+lo);
function ba(v,ii){let n=[0,0],k=[0,0];for(let i of ii){n[y[i]]++;k[y[i]]+=v[i]}return(k[0]/n[0]+k[1]/n[1])/2}
let boots=Array.from({length:1000},()=>{let ii=[];while(ii.length<y.length){let k=Math.floor(r()*y.length);for(let z=0;z<30&&ii.length<y.length;z++)ii.push((k+z)%y.length)}return ii});
let results=names.map((name,j)=>{let ok=dec[j].map((v,i)=>+(v===y[i]));function cmp(b){let diff=ok.map((v,i)=>v-+(dec[b][i]===y[i])),bt=boots.map(ii=>ba(diff,ii)).filter(Number.isFinite).sort((a,b)=>a-b);return {delta:ba(diff,ix),lower:bt[Math.floor(bt.length*.05)],repairs:diff.filter(v=>v===1).length,harms:diff.filter(v=>v===-1).length,flips:dec[j].filter((v,i)=>v!==dec[b][i]).length}}return {name,train:tr.length,support:new Set(tr.map(x=>x.k[j])).size,ba:ba(ok,ix),raw:sum(ok)/ok.length,vsLAST:cmp(0),vsAGE:cmp(1),vsCONTENT:cmp(2),vsSWITCH:cmp(6),vsOCC:cmp(3)}});out.push({lo,hi,n:y.length,code_support:names.map((_,j)=>new Set(te.map(x=>x.k[j])).size),path_distinct:te.filter(x=>x.k[3]!==x.k[8]).length,classes:[0,1].map(k=>y.filter(v=>v===k).length),results})}return {fixtures,checks,histAmbiguous,closedAmbiguous,closedWords,distinctClosedPairs,closures:a.events.length,early:a.events.filter((e,i)=>e-(i?a.events[i-1]:-1)<8).length,windows:out}}
if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(run(require("fs").readFileSync(process.argv[2],"utf8")),null,2));
