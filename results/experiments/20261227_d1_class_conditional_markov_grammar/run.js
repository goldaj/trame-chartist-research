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
let windows=[];
for(const [lo,hi] of [[2015,2016],[2016,2017],[2017,2018],[2018,2019],[2019,2020],[2020,2022]]){
let tr=cases.filter(x=>x.d<Date.UTC(lo,0,1)),te=cases.filter(x=>x.d>=Date.UTC(lo,0,1)&&x.d<Date.UTC(hi,0,1));
A(tr.at(-1).d<te[0].d&&te.length>=365,"split");let f=fit(tr),scores=te.map(x=>all(f,x.w)),y=te.map(x=>x.y),dec=names.map((_,j)=>scores.map(v=>+(v[j]>0))),n=[0,0];for(let z of y)n[z]++;
const ba=(d,ix)=>{let n=[0,0],k=[0,0];for(let i of ix){n[y[i]]++;k[y[i]]+=d[i]}return(k[0]/n[0]+k[1]/n[1])/2};
let ix=te.map((_,i)=>i),b=dec[0],base=ba(b.map((v,i)=>+(v===y[i])),ix),seed=20261227+lo;
function rng(){seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return(seed>>>0)/4294967296}
let boots=Array.from({length:1000},()=>{let ix=[];while(ix.length<te.length){let j=Math.floor(rng()*te.length);for(let z=0;z<30&&ix.length<te.length;z++)ix.push((j+z)%te.length)}return ix});
let results=names.map((name,j)=>{let d=dec[j],ok=d.map((v,i)=>+(v===y[i])),delta=ok.map((v,i)=>v-+(b[i]===y[i])),bt=boots.map(ii=>ba(delta,ii)).filter(Number.isFinite).sort((a,b)=>a-b);return {name,ba:ba(ok,ix),delta:ba(delta,ix),lower:bt[Math.floor(bt.length*.05)],flips:d.filter((v,i)=>v!==b[i]).length,repairs:delta.filter(v=>v===1).length,harms:delta.filter(v=>v===-1).length,changeMass:ba(d.map((v,i)=>+(v!==b[i])),ix),repairMass:ba(delta.map(v=>+(v===1)),ix)}});
windows.push({lo,hi,train:tr.length,test:te.length,prior:f[1].n/tr.length,results,markovReverseDifferent:dec[4].filter((v,i)=>v!==dec[5][i]).length})}
return {fixtures:"PASS",data_fnv1a64:h.toString(16),windows}
}
if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(run(require("fs").readFileSync(process.argv[2],"utf8")),null,2));