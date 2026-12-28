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

function frac(n,d=1){return [BigInt(n),BigInt(d)]}
const cmp=(a,b)=>a[0]*b[1]<b[0]*a[1]?-1:a[0]*b[1]>b[0]*a[1]?1:0;
const add=(a,b)=>[a[0]*b[1]+b[0]*a[1],a[1]*b[1]],mid=(a,b)=>{let r=add(a,b);return [r[0],2n*r[1]]};
function event(w,x,mode){let z=w.map(v=>BigInt(v)*x[1]).concat(x[0]),N=0n,C=0n;for(let v of z){N+=v;C+=N}let q=z.slice().sort((a,b)=>a<b?-1:a>b?1:0),n=z.length,sg=v=>v<0n?-1:v>0n?1:0,a=sg(N),b=sg(n%2?q[(n-1)/2]:q[n/2-1]+q[n/2]),c=sg(2n*C-BigInt(n+1)*N);return n===8||n>=3&&a*(mode?c:b)<0?1+ +(b===c):0}
function partition(w,mode,scale,dist){let pts=[frac(0)];for(let v of w)pts.push(frac(v),frac(-v));if(w.length){let N=sum(w),p=0,S=0;for(let v of w){p+=v;S+=p}let C=2*S-(w.length+1)*N;pts.push(frac(-N),frac(C+N,w.length))}
pts.sort(cmp);pts=pts.filter((x,i)=>!i||cmp(x,pts[i-1])!==0);let bins=[add(pts[0],frac(-1))];for(let i=0;i<pts.length;i++){bins.push(pts[i]);if(i+1<pts.length)bins.push(mid(pts[i],pts[i+1]))}bins.push(add(pts.at(-1),frac(1)));
let counts=Array.from({length:3},()=>[0,0]),mask=[0,0,0];function bound(a,v,upper){let needle=[v[0],v[1]*BigInt(scale)],lo=0,hi=a.length;while(lo<hi){let m=(lo+hi)>>1,c=cmp(a[m],needle);if(c<0||upper&&c===0)lo=m+1;else hi=m}return lo}
for(let i=0;i<bins.length;i++){let x=bins[i],e=event(w,x,mode),y=+(x[0]>0n);mask[e]|=1<<y;for(let k=0;k<2;k++){let a=dist[k],n=i===0?bound(a,pts[0],false):i===bins.length-1?a.length-bound(a,pts.at(-1),true):i%2?bound(a,x,true)-bound(a,x,false):bound(a,pts[i/2],false)-bound(a,pts[i/2-1],true);A(!n||k===y,"sign");counts[e][k]+=n}}
A(counts.reduce((s,v)=>s+v[0],0)===dist[0].length&&counts.reduce((s,v)=>s+v[1],0)===dist[1].length,"mass");return {counts,mask}}
let fixtures=0;const zz=Array.from({length:19},(_,i)=>frac(i-9,3)),dist=[zz.filter(z=>z[0]<=0),zz.filter(z=>z[0]>0)];for(let n=0;n<=4;n++)for(let k=0;k<5**n;k++){let w=[],j=k;for(let i=0;i<n;i++){w.push(j%5-2);j=Math.floor(j/5)}for(let mode of [0,1])for(let s of [1,3]){let a=partition(w,mode,s,dist),b=Array.from({length:3},()=>[0,0]);for(let z of zz)b[event(w,[z[0]*BigInt(s),z[1]],mode)][+(z[0]>0n)]++;A(JSON.stringify(a.counts)===JSON.stringify(b),"fixture");fixtures++}}
const rr=rows.slice(1).map((z,i)=>z.c-rows[i].c),R=parse(rr,"route").states;
const scale=t=>Math.max(1,sum(rr.slice(t-30,t).map(Math.abs)));
const cases=[];for(let t=32;t<rows.length-1;t++){let a=R[t-1],lag=R[t-2],next=R[t],g=next[3]>a[3]?1+next[5]:0,y=+(rr[t]>0),l=+(rr[t-1]>0);A(a[0]>=3&&a[2]<=7,"warmup");let w=rr.slice(t-a[2],t),pw=rr.slice(t-1-lag[2],t-1);A(event(w,frac(rr[t]),a[5])===g,"event parity");cases.push({d:rows[t+1].d,y,l,g,w,mode:a[5],pw,pm:lag[5],s:scale(t),ls:scale(t-1),pl:+(rr[t-2]>0),r:rr[t]})}

const names=["LAST-FIX","LAST-ONLINE","CANDIDATE","CUMUL","RECENT16","LAG16","ALL16","RECENT16-PREVSTATE","ORACLE-CANDIDATE"];
function gate(arr,N){if(arr.length<10)return false;let s=arr.reduce((v,z)=>v+(z.ok?1:-1)/N[z.y],0);return s>0}
function insert(a,x){let l=0,r=a.length;while(l<r){let m=(l+r)>>1;if(cmp(a[m],x)<=0)l=m+1;else r=m}a.splice(l,0,x)}
// Distinct fixtures: no effect from unresolved label; recent vs lag, and two-step delay differ.
let mock=Array.from({length:32},(_,i)=>({y:i%2,ok:i>=16}));A(gate(mock.slice(-16),[16,16])&&!gate(mock.slice(-32,-16),[16,16]),"history order fixture");
A(!gate(mock.slice(0,9),[16,16]),"minimum support fixture");A(gate(mock.slice(-16),[16,16])===gate(mock.concat({y:1,ok:false}).slice(-17,-1),[16,16]),"unresolved exclusion fixture");
const N=[0,0],LC=[[0,0],[0,0]],D=[[[],[]],[[],[]]],H=[[],[]],HALL=[];
const baseline=l=>+((LC[1][l]+2)/(N[1]+4)>(LC[0][l]+2)/(N[0]+4));
let current=null,frozen=null,out=[],history=0,legal=0;
function desc(x){let b=baseline(x.l),a=partition(x.w,x.mode,x.s,D[x.l]),p=a.counts.map(v=>v[0]/N[0]+v[1]/N[1]),mask=a.mask,ex=mask.map(v=>v===1||v===2);let total=sum(p);if(!total||!ex.some(Boolean))return [b,b,mask];let e=p.map((v,i)=>ex[i]?v:-1).indexOf(Math.max(...p.map((v,i)=>ex[i]?v:-1)));return [b,+(mask[e]===2),mask]}
for(let x of cases){
let year=new Date(x.d).getUTCFullYear(),lo=year<2015?null:Math.min(year,2020);
if(lo!==null&&lo!==current){current=lo;frozen=[baseline(0),baseline(1)];out.push({lo,hi:lo===2020?2022:lo+1,history_at_start:history,train_N:N.slice(),records:[]})}
let b,c,pp=null,legalMask=null;
if(sum(N)>=90&&Math.min(...N)>0){[b,c,legalMask]=desc(x);let flip=b!==c,a=H[c];let guards=[gate(a,N),gate(a.slice(-16),N),gate(a.slice(-32,-16),N),gate(HALL.slice(-16),N),gate(a.slice(-18,-2),N)];if(lo!==null){let pred=[frozen[x.l],b,c,...guards.map(g=>flip&&g?c:b),flip&&c===x.y?c:b];out.at(-1).records.push({y:x.y,pred})}if(flip)pp={y:x.y,ok:c===x.y};}
if(legalMask){A(legalMask[x.g]&(1<<x.y),"legal outcome after prediction");legal++}if(pp){H[c].push(pp);HALL.push(pp);history++}N[x.y]++;LC[x.y][x.l]++;insert(D[x.l][x.y],frac(x.r,x.s));
}
const windows=out.map(z=>{let y=z.records.map(v=>v.y),dec=names.map((_,j)=>z.records.map(v=>v.pred[j])),ix=y.map((_,i)=>i),rng2=rng(20261228+z.lo),boots=Array.from({length:1000},()=>{let ii=[];while(ii.length<y.length){let k=Math.floor(rng2()*y.length);for(let n=0;n<30&&ii.length<y.length;n++)ii.push((k+n)%y.length)}return ii});
function ba(v,ii){let n=[0,0],k=[0,0];for(let i of ii){n[y[i]]++;k[y[i]]+=v[i]}return(k[0]/n[0]+k[1]/n[1])/2}
let results=names.map((name,j)=>{let ok=dec[j].map((v,i)=>+(v===y[i]));function compare(b){let diff=ok.map((v,i)=>v-+(dec[b][i]===y[i])),bt=boots.map(ii=>ba(diff,ii)).filter(Number.isFinite).sort((a,b)=>a-b);return {delta:ba(diff,ix),raw_delta:sum(diff)/diff.length,lower:bt[Math.floor(bt.length*.05)],repairs:[0,1].map(k=>diff.filter((v,i)=>v===1&&y[i]===k).length),harms:[0,1].map(k=>diff.filter((v,i)=>v===-1&&y[i]===k).length),flips:dec[j].filter((v,i)=>v!==dec[b][i]).length}}return {name,causal:j<8,ba:ba(ok,ix),raw:sum(ok)/ok.length,vsFIX:compare(0),vsONLINE:compare(1),vsCUMUL:compare(3),vsLAG:compare(5)}});
return {lo:z.lo,hi:z.hi,n:y.length,train_N:z.train_N,history_at_start:z.history_at_start,classes:[0,1].map(k=>y.filter(v=>v===k).length),results}});
return {fixtures,chronology_fixtures:3,legal_pairs:legal,windows}
}
if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(run(require("fs").readFileSync(process.argv[2],"utf8")),null,2));