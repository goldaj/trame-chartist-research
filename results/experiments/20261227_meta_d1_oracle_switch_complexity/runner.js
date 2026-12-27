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

function frontier(y,p){let n=y.length,m=p.length,n1=sum(y),n0=n-n1,den=2*n0*n1;A(n0>0&&n1>0,"classes");let prev=new Int32Array(n*m),cur=new Int32Array(n*m);for(let e=0;e<m;e++)prev[e]=p[e][0]===y[0]?(y[0]?n0:n1):0;
for(let t=1;t<n;t++){
    for(let k=0;k<=t;k++){
        let keep=Math.min(k,t-1)*m,other=k>0?(k-1)*m:-1;
        let mx=-1;if(other>=0)for(let f=0;f<m;f++)mx=Math.max(mx,prev[other+f]);
        for(let e=0;e<m;e++)cur[k*m+e]=Math.max(prev[keep+e],mx)+(p[e][t]===y[t]?(y[t]?n0:n1):0)
    }
    let tmp=prev;prev=cur;cur=tmp
}
let vals=Array.from({length:n},(_,k)=>Math.max(...Array.from({length:m},(_,e)=>prev[k*m+e])));
let union=y.reduce((a,v,i)=>a+(p.some(q=>q[i]===v)?(v?n0:n1):0),0);A(vals.at(-1)===union&&vals.every((v,i)=>!i||v>=vals[i-1]),"union monotone");
let budgets=[...new Set([0,1,2,4,8,16,32,64,128,256,n-1].filter(k=>k<n))];
return {n,maximum:union/den,minToMaximum:vals.indexOf(union),budget:budgets.map(k=>({switches:k,ba:vals[k]/den})),thresholds:[60,70,80,90,95,99,100].map(level=>({level,minSwitches:(()=>{let k=vals.findIndex(v=>100*v>=level*den);return k<0?null:k})()})),raw:vals,den}
}
let fy=[0,1,1,0,1],fp=[[0,0,1,0,0],[1,1,0,1,1],[0,1,0,0,0]],f0=frontier(fy,fp),best=Array(fy.length).fill(-1),n1=sum(fy),n0=fy.length-n1;
for(let i=0;i<3**fy.length;i++){let e=Array.from({length:fy.length},(_,t)=>Math.floor(i/3**t)%3),sw=e.filter((v,t)=>t>0&&v!==e[t-1]).length,v=e.reduce((a,j,t)=>a+(fp[j][t]===fy[t]?(fy[t]?n0:n1):0),0);for(let k=sw;k<fy.length;k++)best[k]=Math.max(best[k],v)}
A(best.join()===f0.raw.join(),"exhaustive fixture");
let tr=cases.filter(x=>x.d<Date.UTC(2020,0,1)),te=cases.filter(x=>x.d>=Date.UTC(2020,0,1)),fit0=fit(tr);A(te.length===731&&tr.length===2913,"cohort");
let pred=te.map(x=>all(fit0,x.w).map(v=>+(v>0))),results=[];
for(let [lo,hi] of [[2020,2021],[2021,2022],[2020,2022]]){
    let idx=te.map((_,i)=>i).filter(i=>te[i].d>=Date.UTC(lo,0,1)&&te[i].d<Date.UTC(hi,0,1)),y=idx.map(i=>te[i].y),p=names.map((_,j)=>idx.map(i=>pred[i][j]));
    for(let [universe,q] of [["six",p],["inverse-witness",[p[0],p[0].map(v=>1-v)]]]){
        let a=frontier(y,q),n1=sum(y),n0=y.length-n1,last=p[0].reduce((z,v,i)=>z+(v===y[i]?(v?n0:n1):0),0)/a.den;delete a.raw;delete a.den;results.push({period:lo===2020&&hi===2022?"2020–21":String(lo),universe,last,...a})
    }
}
return {fixtures:"PASS",data_fnv1a64:h.toString(16),train:tr.length,monitor:te.length,results}
}
if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(run(require("fs").readFileSync(process.argv[2],"utf8")),null,2));