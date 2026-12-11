function switchInfo(w){
 let a=[0],b=[0];for(let i=2;i<w.length;i++){a.push(a.at(-1)+(w[i]!==w[i-1]));b.push(b.at(-1)+(w[i]!==w[i-2]));}
 let A=a.at(-1),B=b.at(-1),base=Math.min(A,B),best=Infinity,opts=[];
 for(let j=2;j<=a.length-3;j++){
   for(let [loss,d] of [[a[j]+B-b[j],1],[b[j]+A-a[j],-1]]){
    if(loss<best){best=loss;opts=[];}
    if(loss===best)opts.push([j,d]);
   }
 }
 const signs=new Set(opts.map(x=>x[1]));
 if(base-best<2||signs.size!==1||opts.length<2)return null;
 const cuts=opts.map(x=>x[0]);return {gain:base-best,dir:opts[0][1],lo:Math.min(...cuts),hi:Math.max(...cuts),count:opts.length,cuts};
}
function scan(w){for(let n=6;n<=w.length;n++){const q=switchInfo(w.slice(0,n));if(q)return {n,...q};}return null;}
function audit(){
const counts={closed:0,fragmented:0,internalHoles:0}, byLength={},seen={},examples={};
for(let i=0;i<4096;i++){
 const w=i.toString(2).padStart(12,'0'),f=scan(w);if(!f)continue;
 const holes=f.hi-f.lo+1-f.count;if(holes<0)throw Error('negative gap');
 counts.closed++;counts.fragmented+=+(holes>0);counts.internalHoles+=holes;
 const a=byLength[f.n]??=[0,0];a[0]++;a[1]+=+(holes>0);
 const key=JSON.stringify([f.n,f.dir,f.gain,f.lo,f.hi]);
 const old=seen[key]; if(old&&old.holes!==holes&&!examples.sameInterval)examples.sameInterval=[old,{w:w.slice(0,f.n),f,holes}];
 seen[key]={w:w.slice(0,f.n),f,holes};
 if(holes&&!examples.fragmented)examples.fragmented=seen[key];
}
if(counts.closed!==324)throw Error('changed closures');
return {counts,byLength,examples};
}

console.log(JSON.stringify(audit(),null,2));
