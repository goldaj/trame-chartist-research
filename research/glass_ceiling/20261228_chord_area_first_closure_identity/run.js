function run(raw){
const A=(x,m)=>{if(!x)throw Error(m)};let h=0xcbf29ce484222325n;for(let i=0;i<raw.length;i++)h=((h^BigInt(raw.charCodeAt(i)))*0x100000001b3n)&0xffffffffffffffffn;A(h.toString(16)==="8bc16902c74ab2e0","hash");
function cents(s){A(/^\d+(?:\.\d{1,2})?$/.test(s),"decimal");let [a,b=""]=s.split(".");return 100*Number(a)+Number((b+"00").slice(0,2))}
const rows=raw.trimEnd().split("\n").slice(1).map(l=>{let a=l.split(",");return {d:Date.parse(a[0].replace(" ","T")),o:cents(a[1]),h:cents(a[2]),l:cents(a[3]),c:cents(a[4])}});A(rows.length===3653&&rows[0].d===Date.UTC(2012,0,1)&&rows.at(-1).d===Date.UTC(2021,11,31),"dates");A(rows.every((r,i)=>r.l>0&&r.l<=Math.min(r.o,r.c)&&Math.max(r.o,r.c)<=r.h&&(!i||r.d-rows[i-1].d===86400000)),"grid");

const sum=a=>a.reduce((x,y)=>x+y,0);function rng(seed){return()=>{seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return(seed>>>0)/4294967296}}



function area(w){let p=0,a=0;for(let v of w){p+=v;a+=p}return [p,2*a-(w.length+1)*p]}
function parse(r,mode,schedule=null){
let w=[],states=[],events=[],lastlen=0,token=0,emissions=0,triggers=0;
for(let i=0;i<r.length;i++){if(mode==="delayed"&&i===0){states.push([0,0,0,0,0]);continue}
w.push(r[i]);let n=w.length,p=area(mode==="unit"?w.map(Math.sign):w),trig=n>=3&&Math.sign(p[0])*Math.sign(p[1])===(mode==="reverse"?1:-1);
let close=mode==="fixed"?n===4:mode==="delayed"?!!schedule[i-1]:n===8||trig;
if(close){let k=area(w);token=3*(Math.sign(k[0])+1)+Math.sign(k[1])+1;lastlen=n;if(trig&&mode!=="fixed"&&mode!=="delayed")triggers++;events.push({i,len:n,trig});w=[];emissions++}
states.push([lastlen,token,w.length,emissions,triggers])}
return {states,events}
}
function all(w){let any=parse(w,"dyn"),rev=parse(w,"reverse"),unit=parse(w,"unit"),fixed=parse(w,"fixed"),schedule=Array(w.length).fill(0);for(let z of any.events)schedule[z.i]=1;let delayed=parse(w,"delayed",schedule);return [any,rev,unit,fixed,delayed]}
const sign=Math.sign;let synthetic=[];
for(let [alphabet,L] of [[[-2,-1,0,1,2],8],[[-4,-2,-1,0,1,2,4],6]]){
let words=0,closures=0,triggers=0,checks=0,counter3=null,legal=new Set(),legalTriggered4=new Set(),legal3=new Set(),n3bad=0,byLength=Array.from({length:9},()=>({trigger:0,cap:0,bad:0}));
function rec(w,N,C,closed){
if(w.length){let n=w.length,old=area(w.slice(0,-1)),now=area(w),r=w.at(-1),linear=sum(w.map((x,i)=>(n-1-2*i)*x));A(now[0]===N&&now[1]===C&&C===old[1]+old[0]-(n-1)*r&&C===linear,"recurrence");checks++;words++;
if(!closed){let trigger=n>=3&&sign(N)*sign(C)<0,cap=n===8;if(trigger||cap){closed=true;closures++;if(trigger){triggers++;byLength[n].trigger++;if(n>=4)A(sign(N)===sign(r),"first closure identity");else if(sign(N)!==sign(r)){n3bad++;byLength[n].bad++;counter3??=w.slice()}if(n>=4)legalTriggered4.add([n,sign(N),sign(C),sign(r)].join(","));else legal3.add([n,sign(N),sign(C),sign(r)].join(","));}else byLength[n].cap++;legal.add([n,sign(N),sign(C),trigger].join(","))}}}
if(w.length===L)return;for(let x of alphabet){let n=w.length+1;rec([...w,x],N+x,C+N-(n-1)*x,closed)}
}
rec([],0,0,false);synthetic.push({alphabet,L,words,checks,closures,triggers,n3bad,counter3,byLength,legal:[...legal].sort(),legalTriggered4:[...legalTriggered4].sort(),legal3:[...legal3].sort()})
}
const rr=rows.slice(1).map((z,i)=>z.c-rows[i].c),a=parse(rr,"dyn");let byLength=Array.from({length:9},()=>({trigger:0,cap:0,bad:0})),start=0,marketChecks=0,emissions=0;
for(let e of a.events){let word=rr.slice(start,e.i+1);A(word.length===e.len,"length");let [N,C]=area(word),last=sign(word.at(-1));if(e.trig){byLength[e.len].trigger++;if(e.len>=4){A(sign(N)===last&&sign(N)*sign(C)<0,"market identity");marketChecks++}else if(sign(N)!==last)byLength[e.len].bad++}else{A(e.len===8,"cap");byLength[e.len].cap++}start=e.i+1;emissions++}
let dist={n:0,age0:0,age0diff:0,agegt0:0,agegt0diff:0,byAge:Array.from({length:8},()=>[0,0])};for(let t=1;t<rows.length;t++){if(rows[t].d<Date.UTC(2020,0,1))continue;let st=a.states[t-1],age=st[2],tokenNet=Math.floor(st[1]/3)-1,cur=sign(rr[t-1]),diff=+(tokenNet!==cur);dist.n++;if(age===0){dist.age0++;dist.age0diff+=diff}else{dist.agegt0++;dist.agegt0diff+=diff}dist.byAge[age][0]++;dist.byAge[age][1]+=diff}
return {synthetic,market:{byLength,marketChecks,emissions,dist}}}
if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(run(require("fs").readFileSync(process.argv[2],"utf8")),null,2));
