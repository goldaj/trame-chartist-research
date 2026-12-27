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

const H=[["NONE",Infinity,Infinity],["SYM365",365,365],["SYM730",730,730],["RECENT0",365,Infinity],["RECENT1",Infinity,365],["MIX365730",365,730]];
const alph=[{name:"LAST",n:2,key:w=>w[7]},{name:"BAGLAST",n:18,key:w=>w[7]*9+w.reduce((a,b)=>a+b,0)}];
function fitR(xs,a,half,origin){let c=[0,1].map(()=>Array(a.n).fill(.5));for(let x of xs){A(x.d<origin,"future");c[x.y][a.key(x.w)]+=2**(-(origin-x.d)/86400000/half[x.y]);}return c.map(t=>{let s=t.reduce((a,b)=>a+b,0);return t.map(v=>v/s)})}
function predict(f,k){return +(f[1][k]>f[0][k])}
const toy=[{w:Array(8).fill(0),d:0,y:0},{w:Array(8).fill(1),d:0,y:1},{w:Array(8).fill(1),d:86400000,y:0},{w:Array(8).fill(0),d:86400000,y:1}];
for(let a of alph)for(let [n,h0,h1] of H){let f=fitR(toy,a,[h0,h1],2*86400000),rev=fitR(toy.map(x=>({...x,y:1-x.y})),a,[h1,h0],2*86400000);for(let y of [0,1]){A(Math.abs(f[y].reduce((a,b)=>a+b,0)-1)<1e-12,"norm");A(f[y].every((v,k)=>v===rev[1-y][k]),"sym")}}

const labels=names.concat(alph.flatMap(a=>H.map(([n])=>a.name+"-"+n)));
function bank(lo,hi){let a=Date.UTC(lo,0,1),tr=cases.filter(x=>x.d<a),te=cases.filter(x=>x.d>=a&&x.d<Date.UTC(hi,0,1)),f=fit(tr),p=te.map(x=>all(f,x.w).map(v=>+(v>0)));
let r=alph.flatMap(b=>H.map(([n,h0,h1])=>{let f=fitR(tr,b,[h0,h1],a);return te.map(x=>predict(f,b.key(x.w)))}));
return {train:tr.length,y:te.map(x=>x.y),p:labels.map((_,j)=>j<6?p.map(x=>x[j]):r[j-6])}}
let bs=[2015,2016,2017,2018,2019].map(y=>bank(y,y+1)),test=bank(2020,2022),oof={y:bs.flatMap(b=>b.y),p:labels.map((_,j)=>bs.flatMap(b=>b.p[j]))};A(oof.y.length===1826&&test.y.length===731,"cohorts");
const seen=new Set(),ids=[];for(let j=0;j<labels.length;j++){let s=oof.p[j].join("");if(!seen.has(s)){ids.push(j);seen.add(s)}}
function choices(a,k){if(k===0)return [[]];return a.flatMap((v,i)=>choices(a.slice(i+1),k-1).map(z=>[v,...z]))}
function metric(b,ii,subset,oracle){let n=[0,0],c=[0,0];for(let i of ii){let y=b.y[i],v=subset.reduce((s,j)=>s+b.p[j][i],0),d=2*v===subset.length?b.p[0][i]:+(2*v>subset.length);n[y]++;c[y]+=oracle?+subset.some(j=>b.p[j][i]===y):+(d===y)}return (c[0]/n[0]+c[1]/n[1])/2}
function uniqueBest(b,ids,k){let ii=b.y.map((_,i)=>i),best=null,high=-1;for(let t of choices(ids.slice(1),k-1)){let s=[0,...t],v=metric(b,ii,s,true);if(v>high){high=v;best=s}}return best}
let tf={y:[0,1,1,0],p:[[0,0,0,0],[1,1,0,1],[0,1,1,0]]};A(uniqueBest(tf,[0,1,2],2).join()==="0,2","fixture selection");A(metric(tf,[0,1,2,3],[0,2],true)===1,"fixture union");
let seed=20261227;function rng(){seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return(seed>>>0)/4294967296} 
let oi=oof.y.map((_,i)=>i),ti=test.y.map((_,i)=>i),periods=[["OOF",oof,oi],["2020",test,ti.slice(0,366)],["2021",test,ti.slice(366)],["2020–21",test,ti]];
let top=ids.slice(1).sort((a,b)=>metric(oof,oi,[b],false)-metric(oof,oi,[a],false)||a-b);
let group=[{name:"LAST",set:[0]},{name:"FULL",set:ids}];for(let k of [2,3,4]){A(k<=ids.length,"unique");group.push({name:"COVER"+k,set:uniqueBest(oof,ids,k)},{name:"TOP"+k,set:[0,...top.slice(0,k-1)]});let comb=choices(ids.slice(1),k-1);for(let z=0;z<16;z++){let j=Math.floor(rng()*comb.length);group.push({name:"RANDOM"+k+"-"+z,set:[0,...comb[j]]});}}
seed=20261227;let boots=Array.from({length:1000},()=>{let ix=[];while(ix.length<ti.length){let j=Math.floor(rng()*ti.length);for(let z=0;z<30&&ix.length<ti.length;z++)ix.push((j+z)%ti.length)}return ix});
let results=group.map(({name,set})=>{let d=ti.map(i=>{let v=set.reduce((s,j)=>s+test.p[j][i],0);return 2*v===set.length?test.p[0][i]:+(2*v>set.length)}),delta=d.map((v,i)=>+(v===test.y[i])-+(test.p[0][i]===test.y[i])),ba=(ix)=>{let n=[0,0],s=[0,0];for(let i of ix){n[test.y[i]]++;s[test.y[i]]+=delta[i]}return(s[0]/n[0]+s[1]/n[1])/2};let b=boots.map(ba).sort((a,b)=>a-b);return {name,experts:set.map(j=>labels[j]),periods:periods.map(([period,b,ii])=>({period,coverage:metric(b,ii,set,true),vote:metric(b,ii,set,false)})),delta:ba(ti),lower:b[50],flips:d.filter((v,i)=>v!==test.p[0][i]).length}});
return {fixtures:"PASS",data_fnv1a64:h.toString(16),oof:oof.y.length,test:test.y.length,roster:labels,unique:ids.map(i=>labels[i]),results}
}
if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(run(require("fs").readFileSync(process.argv[2],"utf8")),null,2));