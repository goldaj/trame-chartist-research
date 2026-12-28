function run(raw,expected){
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
function all(w){let a=parse(w,"route"),b=parse(w,"inverse"),c=parse(w,"alt"),d=parse(w,"med"),e=parse(w,"area"),f=parse(w,"fixed"),schedule=Array(w.length).fill(0);for(let z of a.events)schedule[z.i]=1;let g=parse(w,"delayed",schedule);return [a,b,c,d,e,f,g]}
const rr=rows.slice(1).map((z,i)=>z.c-rows[i].c),a=all(rr),R=a[0].states;
A(JSON.stringify(a[6].events.map(x=>[x.i,x.len]))===JSON.stringify(a[0].events.filter(x=>x.i+1<rr.length).map(x=>[x.i+1,x.len])),"market exact durations");
let cases=[];for(let t=19;t<rows.length-1;t++){let x=+(rr[t-1]>0),states=a.map(z=>z.states[t-1]),lag=R[t-2];A([...states,lag].every(z=>z[0]>=3&&z[0]<=8),"warmup");let joint=q=>162*x+27*(q[0]-3)+q[1];cases.push({k:[x,2*x+states[0][5],6*x+states[0][0]-3,...states.map(joint),joint(lag)],y:+(rows[t+1].c>rows[t].c),d:rows[t+1].d,e:states.map(q=>q[3]),trig:states.map(q=>q[4]),mode:states[0][5]})}
let names=["LAST","MODE","LENGTH","ROUTE","INVERSE","ALT","ALWAYS-MED","ALWAYS-AREA","FIX4","CLOCK-LAG","TOKEN-LAG"],sizes=[2,4,12,324,324,324,324,324,324,324,324];
function fit(xs,j){let f=[0,1].map(y=>{let a=Array(sizes[j]).fill(4/sizes[j]);for(let x of xs)if(x.y===y)a[x.k[j]]++;let n=sum(a);return a.map(v=>v/n)});return f[1].map((v,i)=>v/(v+f[0][i]))}
function runAudit(expected){let out=[],parity=0;
for(let lo of [2015,2016,2017,2018,2019,2020]){let hi=lo===2020?2022:lo+1,tr=cases.filter(x=>x.d<Date.UTC(lo,0,1)),te=cases.filter(x=>x.d>=Date.UTC(lo,0,1)&&x.d<Date.UTC(hi,0,1));let y=te.map(x=>x.y),ix=y.map((_,i)=>i),d0=fit(tr,0),d1=fit(tr,1),base=te.map(x=>+(d0[x.k[0]]>.5)),mode=te.map(x=>+(d1[x.k[1]]>.5)),inv=base.map(x=>1-x),r=rng(20261228+lo);
function ba(v,ii){let n=[0,0],k=[0,0];for(let i of ii){n[y[i]]++;k[y[i]]+=v[i]}return(k[0]/n[0]+k[1]/n[1])/2}
let boots=Array.from({length:1000},()=>{let ii=[];while(ii.length<y.length){let k=Math.floor(r()*y.length);for(let z=0;z<30&&ii.length<y.length;z++)ii.push((k+z)%y.length)}return ii});
let ok=mode.map((v,i)=>+(v===y[i])),b0=base.map((v,i)=>+(v===y[i]));function compare(b){let diff=ok.map((v,i)=>v-+(b[i]===y[i])),bt=boots.map(ii=>ba(diff,ii)).filter(Number.isFinite).sort((a,b)=>a-b);return {delta:ba(diff,ix),raw_delta:sum(diff)/diff.length,lower:bt[Math.floor(bt.length*.05)],repairs:[0,1].map(k=>diff.filter((v,i)=>v===1&&y[i]===k).length),harms:[0,1].map(k=>diff.filter((v,i)=>v===-1&&y[i]===k).length),flips:mode.filter((v,i)=>v!==b[i]).length}}
let obs=compare(base),e=expected.windows.find(w=>w.lo===lo).results;A(Math.abs(ba(b0,ix)-e[0].ba)<1e-12&&Math.abs(ba(ok,ix)-e[1].ba)<1e-12,"BA parity");A(Math.abs(obs.raw_delta-e[1].vsLast.raw_delta)<1e-12&&String(obs.repairs)===String(e[1].vsLast.repairs)&&String(obs.harms)===String(e[1].vsLast.harms),"flip parity");parity+=2;
let cells=[0,1,2,3].map(k=>({key:k,train:[0,1].map(v=>tr.filter(x=>x.k[1]===k&&x.y===v).length),test:[0,1].map(v=>te.filter(x=>x.k[1]===k&&x.y===v).length),last_dec:+(d0[Math.floor(k/2)]>.5),mode_dec:+(d1[k]>.5)}));
let flip=mode.map((v,i)=>+(v!==base[i])),correctChange=b0.map(v=>1-2*v);
function perm(month){let groups=new Map;for(let i of ix){let d=new Date(te[i].d),k=te[i].k[0]+":"+d.getUTCFullYear()+":"+(month?d.getUTCMonth():0);if(!groups.has(k))groups.set(k,[]);groups.get(k).push(i)}let g=[...groups.values()].map(ii=>({ii,k:sum(ii.map(i=>flip[i]))})),pr=rng(20261228+lo+(month?1900:900)),ds=[],ns=[],ge=0,gen=0;
for(let b=0;b<1000;b++){let diff=Array(y.length).fill(0);for(let {ii,k} of g){let jj=ii.slice();for(let j=0;j<k;j++){let v=j+Math.floor(pr()*(jj.length-j));[jj[j],jj[v]]=[jj[v],jj[j]];diff[jj[j]]=correctChange[jj[j]]}A(sum(jj.slice(0,k).map(i=>Math.abs(diff[i])))===k,"stratum")}let delta=ba(diff,ix),n=sum(diff);ds.push(delta);ns.push(n);ge+=+(delta>=obs.delta-1e-12);gen+=+(n>=Math.round(obs.raw_delta*y.length));}
ds.sort((a,b)=>a-b);ns.sort((a,b)=>a-b);return {strata:g.length,median:ds[500],q95:ds[950],median_net:ns[500],q95_net:ns[950],frac_ge:ge/1000,frac_net_ge:gen/1000}}
out.push({lo,hi,train:tr.length,n:y.length,cells,base_ba:ba(b0,ix),mode_ba:ba(ok,ix),base_raw:sum(b0)/y.length,mode_raw:sum(ok)/y.length,inv_ba:1-ba(b0,ix),vsLAST:obs,vsINV:compare(inv),year:perm(false),month:perm(true)})}
return {parity,windows:out}}
return runAudit(expected)}
if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(run(require("fs").readFileSync(process.argv[2],"utf8"),JSON.parse(require("fs").readFileSync(process.argv[3],"utf8"))),null,2));
