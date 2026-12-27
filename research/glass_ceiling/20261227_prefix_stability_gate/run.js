function run(){
const A=(x,m)=>{if(!x)throw Error(m)};
const modes=["FIX2","DYN","DYN-FLUSH","RUN-RETRO","RUN-CAUSAL"];
function parse(w,mode){let events=[],start=0,rule="EQ";
function emit(end,time,r){events.push({start:start+1,end,time,rule:r,word:w.slice(start,end)});start=end}
if(mode.startsWith("RUN")){for(let i=1;i<w.length;i++)if(w[i]!==w[i-1])emit(i,mode==="RUN-RETRO"?i:i+1,"RUN");return events}
for(let i=0;i<w.length;i++){let len=i+1-start;if(mode==="FIX2"){if(len===2)emit(i+1,i+1,"FIX2");continue}
let hit=len>=2&&(rule==="EQ"?(w[i]===w[i-1]):(w[i]!==w[i-1]));if(hit||len===4){emit(i+1,i+1,rule);rule=w[i]==="0"?"EQ":"NE"}}
if(mode==="DYN-FLUSH"&&start<w.length)emit(w.length,w.length,rule);return events}
function validate(w,a){let position=0,prior=0;for(let e of a){A(e.start===position+1&&e.start<=e.end&&e.end<=e.time&&e.time<=w.length&&e.time>prior,"range/order");A(e.word===w.slice(e.start-1,e.end),"word");position=e.end;prior=e.time}A(a.map(e=>e.word).join("")===w.slice(0,position),"reconstruct");return true}
let metrics=[];
for(let mode of modes){let words=0,pairs=0,fail=0,first=null,events=0;for(let n=0;n<=8;n++)for(let x=0;x<2**n;x++){let w=n?x.toString(2).padStart(n,"0"):"";let full=parse(w,mode);validate(w,full);events+=full.length;words++;for(let t=0;t<=n;t++){let pref=w.slice(0,t),a=parse(pref,mode),b=full.filter(e=>e.time<=t);validate(pref,a);pairs++;if(JSON.stringify(a)!==JSON.stringify(b)){fail++;if(first===null)first={word:w,prefix:pref,prefixEvents:a,fullEventsAnnounced:b}}}}
metrics.push({mode,words,pairs,fail,first,events,basicChecks:"PASS"})}
A(metrics.every((r,i)=>(i===2||i===3)?r.fail>0:r.fail===0),"expected");
return {metrics,fixture:"PASS"}
}
if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(run(),null,2));
