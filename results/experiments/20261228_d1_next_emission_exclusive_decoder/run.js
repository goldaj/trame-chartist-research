function run(raw){
const A=(x,m)=>{if(!x)throw Error(m)};let h=0xcbf29ce484222325n;for(let i=0;i<raw.length;i++)h=((h^BigInt(raw.charCodeAt(i)))*0x100000001b3n)&0xffffffffffffffffn;A(h.toString(16)==="8bc16902c74ab2e0","hash");
function cents(s){A(/^\d+(?:\.\d{1,2})?$/.test(s),"decimal");let [a,b=""]=s.split(".");return 100*Number(a)+Number((b+"00").slice(0,2))}
const rows=raw.trimEnd().split("\n").slice(1).map(l=>{let a=l.split(",");return {d:Date.parse(a[0].replace(" ","T")),o:cents(a[1]),h:cents(a[2]),l:cents(a[3]),c:cents(a[4])}});A(rows.length===3653&&rows[0].d===Date.UTC(2012,0,1)&&rows.at(-1).d===Date.UTC(2021,11,31),"dates");A(rows.every((r,i)=>r.l>0&&r.l<=Math.min(r.o,r.c)&&Math.max(r.o,r.c)<=r.h&&(!i||r.d-rows[i-1].d===86400000)),"grid");
const sum=a=>a.reduce((x,y)=>x+y,0);function rng(seed){return()=>{seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return(seed>>>0)/4294967296}}



function content(w){let p=0,a=0;for(let v of w){p+=v;a+=p}let q=w.slice().sort((x,y)=>x-y),n=q.length,md=n%2?q[(n-1)/2]:q[n/2-1]+q[n/2];return [Math.sign(p),Math.sign(md),Math.sign(2*a-(n+1)*p)]}
function parse(r,policy,schedule=null){
let w=[],states=[],events=[],lastlen=0,token=0,emissions=0,triggers=0,mode=+(policy!=="med"&&policy!=="inverse");
for(let i=0;i<r.length;i++){if(policy==="delayed"&&i===0){states.push([0,0,0,0,0,mode]);continue}
let oldmode=mode;w.push(r[i]);let n=w.length,p=content(w),trig=n>=3&&p[0]*p[mode?2:1]<0;
let close=policy==="fixed"?n===4:policy==="delayed"?!!schedule[i-1]:n===8||trig;
if(close){token=9*(p[0]+1)+3*(p[1]+1)+p[2]+1;lastlen=n;if(trig&&policy!=="fixed"&&policy!=="delayed")triggers++;events.push({i,len:n,trig,mode});w=[];emissions++;if(policy==="route")mode=+(p[1]===p[2]);if(policy==="inverse")mode=+(p[1]!==p[2]);if(policy==="alt")mode=1-mode;
}else A(mode===oldmode,"mode changes inside token");
states.push([lastlen,token,w.length,emissions,triggers,mode])}
return {states,events}
}
let fixtures=0;for(let a=0;a<3**6;a++){let n=a,j=[];for(let i=0;i<6;i++){j.push(n%3+.5);n=Math.floor(n/3)}let N=sum(j),g=[0,1,2].map(x=>(j[x]+j[x+3])/N),p=[0,1,2].map(x=>j[x+3]/(j[x]+j[x+3]));A(Math.abs(sum(g.map((v,i)=>v*p[i]))-sum(j.slice(3))/N)<1e-12,"total");fixtures++}
const rr=rows.slice(1).map((z,i)=>z.c-rows[i].c),R=parse(rr,"route").states;
function mask(w,mode){let n=w.length,pts=new Set([0]);for(let v of w){pts.add(v);pts.add(-v)}if(n){let N=sum(w),p=0,ss=0;for(let v of w){p+=v;ss+=p}let C=2*ss-(n+1)*N;pts.add(-N);pts.add(Math.floor((C+N)/n))}let x=[...pts],values=new Set([Math.min(...x)-1,...x,...x.map(v=>v+1)]),m=[0,0,0];for(let v of values){let [a,b,c]=content([...w,v]),k=n+1,e=k===8||k>=3&&a*(mode?c:b)<0?1+ +(b===c):0;m[e]|=v>0?2:1}A(m.some(v=>v&1)&&m.some(v=>v&2),"direction support");return m}
function decode(m,e,base){return m[e]===1?0:m[e]===2?1:base}
function choose(p,m=null){let v=p.map((q,i)=>m&&!m[i]?-1:q);return v.indexOf(Math.max(...v))}
const cases=[];for(let t=19;t<rows.length-1;t++){let l=+(rr[t-1]>0),a=R[t-1],lag=R[t-2],next=R[t],g=next[3]>a[3]?1+next[5]:0;A(a[0]>=3&&a[2]<=7,"warmup");A(a[2]!==7||g>0,"forced closure");A(a[2]>=2||g===0,"min age");let y=+(rows[t+1].c>rows[t].c),m=mask(rr.slice(t-a[2],t),a[5]),old=mask(rr.slice(t-1-lag[2],t-1),lag[5]);A(m[g]&(y?2:1),"real pair legal");cases.push({d:rows[t+1].d,y,l,g,m,old,k:[l,8*l+a[2],16*l+8*a[5]+a[2],16*l+8*lag[5]+lag[2]]})}
const names=["LAST","AGE-DIRECT","MODE-AGE-DIRECT","LAG-DIRECT","MIX-LAST","MIX-AGE","MIX-MODE-AGE","MIX-LAG","ORACLE-EVENT"],sizes=[2,16,32,32];
function fit(tr,te){let N=[0,1].map(y=>tr.filter(x=>x.y===y).length);let weights=N.map(v=>tr.length/(2*v));let Q=Array.from({length:2},()=>Array.from({length:3},()=>[.5,.5]));for(let x of tr)Q[x.l][x.g][x.y]+=weights[x.y];let cond=Q.map(z=>z.map(v=>v[1]/sum(v)));
let dir=[],mix=[],groups=[];for(let j=0;j<4;j++){let k=sizes[j],f=[0,1].map(y=>{let a=Array(k).fill(4/k);for(let x of tr)if(x.y===y)a[x.k[j]]++;let n=sum(a);return a.map(v=>v/n)});let q=f[1].map((v,i)=>v/(v+f[0][i]));dir.push(te.map(x=>q[x.k[j]]));
let F=Array.from({length:k},()=>Array(3).fill(4/(3*k)));for(let x of tr)F[x.k[j]][x.g]+=weights[x.y];F=F.map(v=>v.map(z=>z/sum(v)));let p=te.map(x=>F[x.k[j]]);groups.push(p);mix.push(te.map((x,i)=>sum(p[i].map((z,g)=>z*cond[x.l][g]))))}return {ps:[...dir,...mix,te.map(x=>cond[x.l][x.g])],groups}}
let out=[];for(let lo of [2015,2016,2017,2018,2019,2020]){let hi=lo===2020?2022:lo+1,tr=cases.filter(x=>x.d<Date.UTC(lo,0,1)),te=cases.filter(x=>x.d>=Date.UTC(lo,0,1)&&x.d<Date.UTC(hi,0,1));let {ps,groups}=fit(tr,te),y=te.map(x=>x.y),ix=y.map((_,i)=>i),dec=ps.map(p=>p.map(v=>+(v>.5)));let r=rng(20261228+lo);
let base=dec[0],probs=groups[2],top1=te.map((x,i)=>choose(probs[i])),legal=te.map((x,i)=>choose(probs[i],x.m)),stale=te.map((x,i)=>choose(probs[i],x.old)),lg=te.map((x,i)=>choose(groups[3][i],x.m));
let more=["TOP1-EXCL","LEGAL-TOP1-EXCL","STALE-EXCL","LAG-PG-EXCL","ORACLE-EXCL"];
dec.push(...[top1,legal,stale,lg,te.map(x=>x.g)].map((a,j)=>te.map((x,i)=>decode(j===2?x.old:x.m,a[i],base[i]))));
let attribution=[top1,legal,stale,lg,te.map(x=>x.g)].map((a,j)=>{let selected=0,correctE=0,correctY=0,exclusiveTrue=0,baseWrong=0;
for(let i=0;i<te.length;i++){let x=te[i],m=j===2?x.old:x.m;if(x.m[x.g]===1||x.m[x.g]===2)exclusiveTrue++;if(m[a[i]]===1||m[a[i]]===2){selected++;correctE+=+(a[i]===x.g);correctY+=+(decode(m,a[i],base[i])===x.y);baseWrong+=+(base[i]!==x.y)}}
return {name:more[j],selected,correctE,correctY,exclusiveTrue,baseWrong}});

function ba(v,ii){let n=[0,0],k=[0,0];for(let i of ii){n[y[i]]++;k[y[i]]+=v[i]}return(k[0]/n[0]+k[1]/n[1])/2}
let boots=Array.from({length:1000},()=>{let ii=[];while(ii.length<y.length){let k=Math.floor(r()*y.length);for(let z=0;z<30&&ii.length<y.length;z++)ii.push((k+z)%y.length)}return ii});
let results=[...names,...more].map((name,j)=>{let ok=dec[j].map((v,i)=>+(v===y[i]));function cmp(b){let diff=ok.map((v,i)=>v-+(dec[b][i]===y[i])),bt=boots.map(ii=>ba(diff,ii)).filter(Number.isFinite).sort((a,b)=>a-b);return {delta:ba(diff,ix),raw_delta:sum(diff)/diff.length,lower:bt[Math.floor(bt.length*.05)],repairs:[0,1].map(k=>diff.filter((v,i)=>v===1&&y[i]===k).length),harms:[0,1].map(k=>diff.filter((v,i)=>v===-1&&y[i]===k).length),flips:dec[j].filter((v,i)=>v!==dec[b][i]).length}}return {name,causal:j<8||j>=9&&j<13,ba:ba(ok,ix),balanced_nll:j<9?ba(ps[j].map((p,i)=>-Math.log(y[i]?p:1-p)),ix):null,vsLast:cmp(0),vsDirect:cmp(j>=4&&j<8?j-4:0),vsMixLast:cmp(4),vsMixMode:cmp(6),vsLegal:cmp(10),vsStale:cmp(11)}});
out.push({lo,hi,n:y.length,train:tr.length,attribution,legalTopChanges:legal.filter((v,i)=>v!==top1[i]).length,train_group_counts:[0,1,2].map(g=>tr.filter(x=>x.g===g).length),group_counts:[0,1,2].map(g=>te.filter(x=>x.g===g).length),group_predictions:groups.map((p,j)=>({name:names[j+4],top1:sum(p.map((v,i)=>+(v.indexOf(Math.max(...v))===te[i].g)))/te.length,balanced_target_nll:ba(p.map((v,i)=>-Math.log(v[te[i].g])),ix)})),results})}
return {fixtures,windows:out}
}
if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(run(require("fs").readFileSync(process.argv[2],"utf8")),null,2));
