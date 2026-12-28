function run(raw){
const A=(x,m)=>{if(!x)throw Error(m)};let h=0xcbf29ce484222325n;for(let i=0;i<raw.length;i++)h=((h^BigInt(raw.charCodeAt(i)))*0x100000001b3n)&0xffffffffffffffffn;A(h.toString(16)==="8bc16902c74ab2e0","hash");
function cents(s){A(/^\d+(?:\.\d{1,2})?$/.test(s),"decimal");let [a,b=""]=s.split(".");return 100*Number(a)+Number((b+"00").slice(0,2))}
const rows=raw.trimEnd().split("\n").slice(1).map(l=>{let a=l.split(",");return {d:Date.parse(a[0].replace(" ","T")),o:cents(a[1]),h:cents(a[2]),l:cents(a[3]),c:cents(a[4]),v:Math.round(Number(a[5])*1e8)}});A(rows.length===3653&&rows[0].d===Date.UTC(2012,0,1)&&rows.at(-1).d===Date.UTC(2021,11,31),"dates");A(rows.every((r,i)=>Number.isSafeInteger(r.v)&&r.v>=0&&r.l>0&&r.l<=Math.min(r.o,r.c)&&Math.max(r.o,r.c)<=r.h&&(!i||r.d-rows[i-1].d===86400000)),"grid");

const sum=a=>a.reduce((x,y)=>x+y,0);function rng(seed){return()=>{seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return(seed>>>0)/4294967296}}



function content(w){let p=0,a=0;for(let v of w){p+=v;a+=p}let q=w.slice().sort((x,y)=>x-y),n=q.length,md=n%2?q[(n-1)/2]:q[n/2-1]+q[n/2];return [Math.sign(p),Math.sign(md),Math.sign(2*a-(n+1)*p)]}
function closure(w,mode){for(let n=3;n<=8;n++){let p=content(w.slice(0,n));if(n===8||p[0]*p[mode?2:1]<0)return n}throw Error("closure")}
function arms(w,v,lag){let p=content(w),vote=x=>Math.sign(sum(w.map((r,j)=>Math.sign(r)*x[j]))),u=w.map(()=>1);
return [v,u,lag,v.slice().reverse()].map(x=>+(vote(x)===p[0])).concat(+(p[1]===p[2]))}
let fixtures=0,modeDisagree=0,differentClosure=0;for(let u=0;u<3**8;u++){let w=[],k=u;for(let j=0;j<8;j++){w.push(k%3-1);k=Math.floor(k/3)}let med=closure(w,0),area=closure(w,1);
let first=[0,1].map(m=>{let r=[];for(let n=3;n<=7;n++){let p=content(w.slice(0,n));if(p[0]*p[m?2:1]<0)r.push(n)}return r[0]??8});A(med===first[0]&&area===first[1],"closure equality");differentClosure+=+(med!==area);
for(let q=0;q<2**3;q++){let v=[1+q%2,1+(q>>1)%2,1+(q>>2)%2],p=w.slice(0,3),z=arms(p,v,v);modeDisagree+=+(z[0]!==z[1]);A(String(z)===String(arms(p.map(x=>4*x),v.map(x=>9*x),v.map(x=>9*x))),"scale invariant");fixtures++}}
let rr=rows.slice(1).map((z,i)=>z.c-rows[i].c),vol=rows.slice(1).map(z=>z.v),pos=0,mode=1,events=[],names=["VOLUME","UNIT","LAGVOL","REVERSE","GEOM"];
while(pos+3<=rr.length){let end=pos;while(end<rr.length&&end-pos<8){end++;let p=content(rr.slice(pos,end));if(end-pos>=3&&(p[0]*p[mode?2:1]<0||end-pos===8))break}
let w=rr.slice(pos,end),p=content(w);if(w.length<3||w.length<8&&!(p[0]*p[mode?2:1]<0))break;
let next=arms(w,vol.slice(pos,end),w.map((_,j)=>pos+j?vol[pos+j-1]:0));if(end+8<=rr.length){let n=rr.slice(end,end+8),lens=[closure(n,0),closure(n,1)];
events.push({d:rows[end].d,len:w.length,next,lens,net:p[0]})}
mode=next[0];pos=end}
let out=[];for(let lo of [2015,2016,2017,2018,2019,2020]){let hi=lo===2020?2022:lo+1,z=events.filter(x=>x.d>=Date.UTC(lo,0,1)&&x.d<Date.UTC(hi,0,1)),diff=z.filter(x=>x.lens[0]!==x.lens[1]).length;
let comparisons=names.map((name,j)=>{let dif=z.filter(x=>x.next[0]!==x.next[j]),changed=dif.filter(x=>x.lens[0]!==x.lens[1]);return {name,modeDisagreement:dif.length,lengthDisagreement:changed.length,lengthSameDespiteMode:dif.length-changed.length,volumeShorter:changed.filter(x=>x.lens[x.next[0]]<x.lens[x.next[j]]).length,volumeLonger:changed.filter(x=>x.lens[x.next[0]]>x.lens[x.next[j]]).length}});out.push({lo,hi,events:z.length,medAreaLengthDisagree:diff,modeArea:z.filter(x=>x.next[0]).length,comparisons})}
return {fixtures,syntheticEightWords:3**8,differentClosure,modeDisagree,fullEvents:events.length,windows:out}
}
if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(run(require("fs").readFileSync(process.argv[2],"utf8")),null,2));
