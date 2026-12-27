function run(raw){
const A=(x,m)=>{if(!x)throw Error(m)};
let h=0xcbf29ce484222325n;for(let i=0;i<raw.length;i++)h=((h^BigInt(raw.charCodeAt(i)))*0x100000001b3n)&0xffffffffffffffffn;A(h.toString(16)==="8bc16902c74ab2e0","hash");
const rows=raw.trimEnd().split("\n").slice(1).map(l=>{let a=l.split(",");return {d:Date.parse(a[0].replace(" ","T")),c:+a[4]}});A(rows.length===3653&&rows[0].d===Date.UTC(2012,0,1)&&rows.at(-1).d===Date.UTC(2021,11,31),"dates");A(rows.every((r,i)=>r.c>0&&(!i||r.d-rows[i-1].d===86400000)),"grid");
const s=rows.slice(1).map((r,i)=>+(r.c>rows[i].c));
const cases=[];for(let t=7;t<s.length-1;t++)cases.push({w:s.slice(t-7,t+1),y:s[t+1],d:rows[t+2].d});
const names=["LAST","WORD","BAG","POSITION","MARKOV","MARKOV-REVERSE"];
const arr=n=>Array(n).fill(0),mat=(n,m)=>Array.from({length:n},()=>arr(m)),key=w=>w.reduce((a,b)=>a*2+b,0),sum=w=>w.reduce((a,b)=>a+b,0);
function fit(xs){let c=[0,1].map(()=>({n:0,word:arr(256),bag:arr(9),pos:mat(8,2),start:arr(2),revstart:arr(2),trans:mat(2,2),revtrans:mat(2,2)}));
for(const {w,y} of xs){let t=c[y];t.n++;t.word[key(w)]++;t.bag[sum(w)]++;w.forEach((v,i)=>t.pos[i][v]++);t.start[w[0]]++;t.revstart[w[7]]++;for(let i=1;i<8;i++){t.trans[w[i-1]][w[i]]++;t.revtrans[w[i]][w[i-1]]++}}return c;}
function p(a,i){return(a[i]+.5)/(sum(a)+a.length*.5)}
function likelihood(t,w,j){if(j===1)return p(t.word,key(w));if(j===2)return p(t.bag,sum(w));if(j===3)return w.reduce((v,b,i)=>v*p(t.pos[i],b),1);let x=j===5?w.slice().reverse():w,start=j===5?t.revstart:t.start,m=j===5?t.revtrans:t.trans;return x.slice(1).reduce((v,b,i)=>v*p(m[x[i]],b),p(start,x[0]));}
function all(f,w){let prior=f[1].n/(f[0].n+f[1].n),pp=(f[1].pos[7][w[7]]+.5)/(f[0].pos[7][w[7]]+f[1].pos[7][w[7]]+1);
return [Math.log(pp/(1-pp))-Math.log(prior/(1-prior)),...names.slice(1).map((_,i)=>Math.log(likelihood(f[1],w,i+1)/likelihood(f[0],w,i+1)))];}
const words=Array.from({length:256},(_,i)=>Array.from({length:8},(_,j)=>(i>>(7-j))&1));const fx=words.map(w=>({w,y:w[0]^w[7]})).concat([{w:words[0],y:1},{w:words[3],y:1}]);let f=fit(fx),inv=fit(fx.map(({w,y})=>({w,y:1-y})));
for(let j of [1,3,4,5])for(let t of f)A(Math.abs(words.reduce((a,w)=>a+likelihood(t,w,j),0)-1)<1e-10,"normalization");
for(let t of f)A(Math.abs(t.bag.reduce((a,_,i)=>a+p(t.bag,i),0)-1)<1e-10,"bag normalization");
for(let w of words){let a=all(f,w),b=all(inv,w);A(a.every((v,i)=>Math.abs(v+b[i])<1e-10),"class swap");}


const states=["PATTERN","BAG","MAG","WEEK","BAGMAG","CONTROL"];
function bank(lo,hi){let a=Date.UTC(lo,0,1),tr=cases.filter(x=>x.d<a),te=cases.filter(x=>x.d>=a&&x.d<Date.UTC(hi,0,1)),f=fit(tr);return te.map(x=>{let scores=all(f,x.w),p=[0,1,4].map(j=>+(scores[j]>0)),pattern=key(p),k=sum(x.w),bag=k<=2?0:k<=5?1:2,idx=(x.d-rows[0].d)/86400000,m=Math.abs(Math.log(rows[idx-1].c/rows[idx-2].c)),mag=m<.01?0:m<.03?1:2,day=Math.floor(x.d/86400000)-1,week=new Date(x.d-86400000).getUTCDay(),z=(day^20261227)|0;z^=z<<13;z^=z>>>17;z^=z<<5;let control=(z>>>0)%7;return {p,y:x.y,keys:[pattern,pattern*3+bag,pattern*3+mag,pattern*7+week,pattern*9+bag*3+mag,pattern*7+control],d:x.d}})}
let oo=[2015,2016,2017,2018,2019].flatMap(y=>bank(y,y+1)),te=bank(2020,2022);A(oo.length===1826&&te.length===731,"cohort");
function fitState(xs,j,min){let n=[0,0],m=new Map();for(let x of xs){n[x.y]++;let k=x.keys[j],a=m.get(k)||[0,0];a[x.y]++;m.set(k,a)}let directions=new Map();for(let [k,a] of m)if(sum(a)>=min&&a[0]*n[1]!==a[1]*n[0])directions.set(k,+(a[1]*n[0]>a[0]*n[1]));return {directions,counts:m}}
function apply(xs,j,f){return xs.map(x=>x.p.every(v=>v===x.p[0])?x.p[0]:f.directions.get(x.keys[j])??x.p[0])}
const toy=[{p:[0,1,0],y:1,keys:[2]},{p:[0,1,0],y:1,keys:[2]},{p:[1,1,1],y:0,keys:[7]},{p:[0,1,1],y:0,keys:[3]}];A(apply(toy,0,fitState(toy,0,0)).join()==="1,1,1,0","oracle fixture");
let y=te.map(x=>x.y),ix=te.map((_,i)=>i),base=te.map(x=>x.p[0]),vote=te.map(x=>+(sum(x.p)>=2)),free=te.map(x=>+(x.p.includes(x.y)));
let ba=(ok,ii)=>{let n=[0,0],k=[0,0];for(let i of ii){n[y[i]]++;k[y[i]]+=ok[i]}return(k[0]/n[0]+k[1]/n[1])/2};
let seed=20261227;function rng(){seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return(seed>>>0)/4294967296}let boots=Array.from({length:1000},()=>{let ix=[];while(ix.length<te.length){let j=Math.floor(rng()*te.length);for(let z=0;z<30&&ix.length<te.length;z++)ix.push((j+z)%te.length)}return ix});
function metrics(d){let ok=d.map((v,i)=>+(v===y[i])),delta=ok.map((v,i)=>v-+(base[i]===y[i])),bt=boots.map(ii=>ba(delta,ii)).filter(Number.isFinite).sort((a,b)=>a-b);return{ba:ba(ok,ix),delta:ba(delta,ix),lower:bt[50],flips:d.filter((v,i)=>v!==base[i]).length,repairs:delta.filter(v=>v===1).length,harms:delta.filter(v=>v===-1).length}}
let result=states.map((name,j)=>{let f=fitState(oo,j,20),o=fitState(te,j,0),o20=fitState(te,j,20),d=apply(te,j,f),p=apply(te,j,o),r=apply(te,j,o20);A(ba(p.map((v,i)=>+(v===y[i])),ix)+1e-12>=ba(d.map((v,i)=>+(v===y[i])),ix),"oracle dominance");let sizes=[...o.counts.values()].map(sum).sort((a,b)=>a-b);return{name,observedOOF:f.counts.size,observedTest:o.counts.size,medianTestCell:sizes[Math.floor(sizes.length/2)],unsupported:te.filter(x=>sum(f.counts.get(x.keys[j])||[0,0])<20).length,causal:metrics(d),oracle:metrics(p),oracleMin20:metrics(r)}})
return{fixtures:"PASS",data_fnv1a64:h.toString(16),oof:oo.length,test:te.length,LAST:metrics(base),vote:metrics(vote),freeOracle:ba(free,ix),results:result}
}
if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(run(require("fs").readFileSync(process.argv[2],"utf8")),null,2));