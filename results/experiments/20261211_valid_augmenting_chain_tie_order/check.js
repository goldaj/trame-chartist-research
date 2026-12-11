function run(){
function matches(x,y){
 let opts=[],best=-1;
 function rec(a,mask,n){
  if(a.length===x.length){if(n>best){opts=[];best=n;}if(n===best)opts.push(a);return;}
  rec([...a,-1],mask,n);
  for(let j=0;j<y.length;j++)if(!(mask&(1<<j))&&Math.abs(x[a.length]-y[j])<=1)rec([...a,j],mask|(1<<j),n+1);
 }
 rec([],0,0);return {opts,best};
}
function cost(a,b){return a.map((j,i)=>j>=0&&j!==b[i]).filter(Boolean).length;}
let prefixes=0,gains=0,underAny=0,underAll=0,lexMax=0,lexMin=0,tieOnly=0,byPrefix={},maxOnly=null;
for(let i=0;i<4**7;i++){
 const w=Array.from({length:7},(_,k)=>(i>>(k*2))&3),x=w.slice(0,3);
 for(let k=2;k<=4;k++){
  const y=w.slice(3,3+k),old=matches(x,y.slice(0,-1)),now=matches(x,y);
  prefixes++; if(now.best===old.best)continue;gains++;
  const costs=old.opts.map(a=>Math.min(...now.opts.map(b=>cost(a,b))));
  const can=Math.max(...costs)>=2,must=Math.min(...costs)>=2,max=costs.at(-1)>=2,min=costs[0]>=2;
  lexMax+=max;lexMin+=min;underAny+=can;underAll+=must;tieOnly+=can&&!must;
  if(max!==min&&maxOnly===null)maxOnly={x,y,old:old.opts,costs};
  if(!byPrefix[k])byPrefix[k]={};const key=[can,must,max,min].map(Number).join('');
  byPrefix[k][key]=(byPrefix[k][key]??0)+1;
 }
}
return {prefixes,gains,lexMax,lexMin,underAny,underAll,tieOnly,byPrefix,maxOnly};
}
console.log(JSON.stringify(run()));
