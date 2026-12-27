function run(raw){
let assert=(x,m)=>{if(!x)throw Error(m)};
let h=0xcbf29ce484222325n;for(let i=0;i<raw.length;i++)h=((h^BigInt(raw.charCodeAt(i)))*0x100000001b3n)&0xffffffffffffffffn;assert(h.toString(16)==="8bc16902c74ab2e0","hash");
let rows=raw.trimEnd().split("\n").slice(1).map(l=>{let a=l.split(",");return {d:Date.parse(a[0].replace(" ","T")),c:+a[4]}});assert(rows.length===3653&&rows[0].d===Date.UTC(2012,0,1)&&rows.at(-1).d===Date.UTC(2021,11,31),"dates");assert(rows.every((r,i)=>r.c>0&&(!i||r.d-rows[i-1].d===86400000)),"grid");
const lags=[1,2,4,8,16],pairs=lags.flatMap(a=>lags.map(b=>[a,b]));
let seed=20261227;function rng(){seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return(seed>>>0)/4294967296}
const real=rows.slice(1).map((r,i)=>+(r.c>rows[i].c));
function make(nonnull,sd){seed=sd;let s=Array.from({length:17},()=>+(rng()<.5));while(s.length<real.length){let t=s.length-1,signal=s[t-(s[t]===0?2:8)],u=rng();s.push(nonnull?(u<.65?signal:1-signal):+(u<.5))}return s}
function feature(s,t,mode,pair){let z=s[t];if(mode==="LAST")return z;if(mode==="TWO-TAP")return s[t-pair[0]]*2+s[t-pair[1]];return z*2+s[t-pair[mode==="FIXED"?0:z]]}
let dummy=["ADAPT","TWO-TAP","FIXED","LAST"];for(let m of dummy){let s=make(true,1234).slice(0,30),v=feature(s,20,m,[2,8]);s[21]=1-s[21];assert(feature(s,20,m,[2,8])===v,"future fixture")}
assert(make(false,1234).length===3652,"null size");let trainN=0;for(let t=16;t<real.length-1;t++){if(rows[t+2].d<Date.UTC(2020,0,1))trainN++}
let allT=Array.from({length:real.length-17},(_,i)=>i+16),tr=allT.slice(0,trainN),te=allT.slice(trainN),nfit=Math.floor(trainN*.7),fi=tr.slice(0,nfit),va=tr.slice(nfit);
assert(te.length===731&&rows[tr.at(-1)+2].d<Date.UTC(2020,0,1)&&rows[te[0]+2].d===Date.UTC(2020,0,1),"split");
const ba=(y,p)=>{let n=[0,0],c=[0,0];for(let i=0;i<y.length;i++){n[y[i]]++;c[y[i]]+=+(p[i]===y[i])}return(c[0]/n[0]+c[1]/n[1])/2};
function fitted(s,fit,test,mode,pair){let n=[0,0,0,0],k=[0,0,0,0],ln=[0,0],lk=[0,0],sum=0;for(let t of fit){let code=feature(s,t,mode,pair),y=s[t+1];n[code]++;k[code]+=y;ln[s[t]]++;lk[s[t]]+=y;sum+=y}let prior=sum/fit.length;return test.map(t=>{let code=feature(s,t,mode,pair),z=s[t],p=n[code]>=20?(k[code]+1)/(n[code]+2):ln[z]>=20?(lk[z]+1)/(ln[z]+2):prior;return +(p>prior)})}
function best(s,mode,candidates){let y=va.map(t=>s[t+1]),max=-1,bp=null;for(let pair of candidates){let p=fitted(s,fi,va,mode,pair),v=ba(y,p);if(v>max){max=v;bp=pair}}return bp}
function evalset(s,synthetic){let f=best(s,"FIXED",lags.map(a=>[a,a])),a=best(s,"ADAPT",pairs),b=best(s,"TWO-TAP",pairs),spec=[["LAST",[1,1]],["FIXED",f],["ADAPT",a],["TWO-TAP",b],["SWAP",a.slice().reverse()]];if(synthetic)spec.push(["KNOWN",[2,8]]);let y=te.map(t=>s[t+1]),preds=spec.map(([m,p])=>fitted(s,tr,te,m==="SWAP"||m==="KNOWN"?"ADAPT":m,p));let base=preds[0],bb=ba(y,base);
let out=spec.map(([name,pair],j)=>{let p=preds[j],score=ba(y,p),d=p.map((v,i)=>+(v===y[i])-+(base[i]===y[i]));let r={name,pair,ba:score,delta:score-bb,repairs:d.filter(v=>v===1).length,harms:d.filter(v=>v===-1).length,flips:p.filter((v,i)=>v!==base[i]).length};if(!synthetic){seed=20261227;let ds=[];for(let k=0;k<1000;k++){let n=[0,0],c=[0,0],j=0;while(j<y.length){let start=Math.floor(rng()*y.length);for(let z=0;z<30&&j<y.length;z++,j++){let i=(start+z)%y.length;n[y[i]]++;c[y[i]]+=d[i]}}ds.push((c[0]/n[0]+c[1]/n[1])/2)}ds.sort((a,b)=>a-b);r.lower=ds[49]}return r});return out}
let synth=[];for(let sd=20261227;sd<20261233;sd++)for(let nonnull of [true,false])synth.push({seed:sd,condition:nonnull?"injected":"null",results:evalset(make(nonnull,sd),true)});
return {fixtures:"PASS",data_fnv1a64:h.toString(16),train:tr.length,validation:va.length,test:te.length,synth,real:evalset(real,false)}
}
if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(run(require("fs").readFileSync(process.argv[2],"utf8")),null,2));
