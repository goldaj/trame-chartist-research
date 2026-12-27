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

function percentile(sorted,v){let a=0,b=sorted.length;while(a<b){let m=(a+b)>>1;if(sorted[m]<v)a=m+1;else b=m}let lo=a;b=sorted.length;while(a<b){let m=(a+b)>>1;if(sorted[m]<=v)a=m+1;else b=m}return(lo+a)/(2*sorted.length)}
A(percentile([1,1,3,4],1)===.25&&percentile([1,1,3,4],2)===.5,"midranks");
A(percentile([1,1,3,4],3)===percentile([3,3,7,9],7),"monotone");
function fold(lo,hi){let tr=cases.filter(x=>x.d<Date.UTC(lo,0,1)),te=cases.filter(x=>x.d>=Date.UTC(lo,0,1)&&x.d<Date.UTC(hi,0,1));A(tr.at(-1).d<te[0].d,"split");let fit0=fit(tr),scores=tr.map(x=>all(fit0,x.w)),sort=names.map((_,j)=>scores.map(v=>v[j]).sort((a,b)=>a-b));function transform(x){let z=all(fit0,x.w),r=z.map((v,j)=>percentile(sort[j],v)),votes=z.filter(v=>v>0).length,hard=+(votes>3||(votes===3&&z[0]>0)),raw=sum(z)/6,rank=sum(r)/6,ss=r.slice().sort((a,b)=>a-b),med=(ss[2]+ss[3])/2;return {y:x.y,s:[...z,hard,raw,raw,rank,rank,med]}}let a=te.map(transform),before=transform(te[0]);te.slice(1).reverse().map(transform);A(JSON.stringify(before)===JSON.stringify(transform(te[0])),"suffix independent");return a}
function ba(y,p){let n=[0,0],k=[0,0];for(let i=0;i<y.length;i++){n[y[i]]++;k[y[i]]+=+(p[i]===y[i])}return(k[0]/n[0]+k[1]/n[1])/2}
function threshold(y,x){let order=x.map((v,i)=>[v,y[i]]).sort((a,b)=>a[0]-b[0]),n1=y.reduce((a,b)=>a+b,0),n0=y.length-n1;A(n0>0&&n1>0,"classes");let c0=0,c1=n1,best=.5,t=-Infinity,wins=0,neg=0;
for(let i=0;i<order.length;){let j=i,a=0,b=0;while(j<order.length&&order[j][0]===order[i][0]){order[j][1]?b++:a++;j++}wins+=b*(neg+a/2);neg+=a;c0+=a;c1-=b;let z=(c0/n0+c1/n1)/2;if(z>best+1e-14){best=z;t=order[i][0]}i=j}
return {t,best,auc:wins/(n0*n1)}}
let fixtureY=[0,1,0,1],fixtureX=[0,1,1,2],fcheck=threshold(fixtureY,fixtureX);
A(Math.abs(fcheck.best-Math.max(...[-Infinity,0,1,2].map(t=>ba(fixtureY,fixtureX.map(v=>+(v>t))))))<1e-12,"ceiling");A(Math.abs(fcheck.auc-.875)<1e-12,"AUC fixture");
let oof=[];for(let y=2015;y<=2019;y++)oof.push(...fold(y,y+1));let te=fold(2020,2022);A(te.length===731&&oof.length===1826,"cohort");
let nm=[...names,"HARD","RAW","RAW-OOF","RANK","RANK-OOF","MEDIAN-OOF"],oy=oof.map(v=>v.y),y=te.map(v=>v.y),cut=[0,0,0,0,0,0,.5,0,threshold(oy,oof.map(v=>v.s[8])).t,.5,threshold(oy,oof.map(v=>v.s[10])).t,threshold(oy,oof.map(v=>v.s[11])).t];
let pred=nm.map((_,j)=>te.map(v=>+(v.s[j]>cut[j]))),base=pred[0],n=[0,0];for(let z of y)n[z]++;
let seed=20261227;function rng(){seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return(seed>>>0)/4294967296}let bts=Array.from({length:1000},()=>{let ix=[];while(ix.length<te.length){let s=Math.floor(rng()*te.length);for(let z=0;z<30&&ix.length<te.length;z++)ix.push((s+z)%te.length)}return ix});
let results=nm.map((name,j)=>{let p=pred[j],d=p.map((v,i)=>+(v===y[i])-+(base[i]===y[i]));let bt=bts.map(ix=>{let n=[0,0],k=[0,0];for(let i of ix){n[y[i]]++;k[y[i]]+=d[i]}return(k[0]/n[0]+k[1]/n[1])/2}).filter(Number.isFinite).sort((a,b)=>a-b);let rank=threshold(y,te.map(v=>v.s[j]));A(rank.best+1e-12>=ba(y,p),"oracle bound");return {name,ba:ba(y,p),delta:ba(y,p)-ba(y,base),lower:bt[49],repairs:d.filter(v=>v===1).length,harms:d.filter(v=>v===-1).length,flips:p.filter((v,i)=>v!==base[i]).length,auc:rank.auc,oracle:rank.best,oof_ba:ba(oy,oof.map(v=>+(v.s[j]>cut[j])))}});
return {fixtures:"PASS",data_fnv1a64:h.toString(16),oof:oof.length,monitor:te.length,results}
}
if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(run(require("fs").readFileSync(process.argv[2],"utf8")),null,2));