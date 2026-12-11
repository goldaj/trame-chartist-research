function cuts(w,mode="main"){
 let p=0,t=0,A=0,B=0,a0=0,b0=0,p0=0,t0=0,local=0,first=0;
 for(let i=0;i<w.length;i++){
  const d=w[i]<2?-1:1, h=(mode==="uniform"?1:(1+2*(w[i]%2)));
  A+=(2*p+d)*h;a0+=(2*(p-p0)+d)*h;p+=d;t+=h;
  if((i+1)%3)continue;
  B+=(p0+p)*(t-t0);b0=a0-(p-p0)*(t-t0);local+=b0;
  a0=0;p0=p;t0=t;
  const fine=A-p*t,coarse=B-p*t;
  if(fine!==coarse+local)throw Error("fine-coarse decomposition");
  if(i>=5 && ((mode==="local"?local:coarse)*fine<0))return [i+1,Math.sign(fine),Math.abs(local)];
 }
 return [0,0,0];
}
function area(d,h){
 let a=0;
 for(let i=0;i<d.length;i++)for(let j=i+1;j<d.length;j++)a+=d[i]*h[j]-d[j]*h[i];
 return a;
}
function audit(){
 let n=0,closures=0,strictDominance=0,equal=0,contradictionAt6=0,contradictionAt9=0;
 for(let a=0;a<4**9;a++){
  const w=Array.from({length:9},(_,i)=>(a>>(2*i))&3);
  const x=w.map(s=>s<2?-1:1),t=w.map(s=>1+2*(s%2));let first=0;
  let d=[],h=[],res=0;
  for(let i=0;i<9;i+=3){
   const q=x.slice(i,i+3),r=t.slice(i,i+3);const l=area(q,r);
   if(area(q.slice().reverse(),r.slice().reverse())!==-l)throw Error("local reverse");
   d.push(q.reduce((a,b)=>a+b));h.push(r.reduce((a,b)=>a+b));res+=l;
   const coarse=area(d,h),fine=area(x.slice(0,i+3),t.slice(0,i+3));
   if(fine!==coarse+res)throw Error("telescoping");
   if(i>=3){
    n++;
    const hit=coarse*fine<0;
    if(hit!==((coarse*res<0)&&Math.abs(res)>Math.abs(coarse)))throw Error("scalar criterion");
    if(coarse*res<0&&Math.abs(res)===Math.abs(coarse))equal++;
    if(hit){strictDominance++;if(i===3)contradictionAt6++;else contradictionAt9++;if(!first)first=i+3;}
   }
  }
  if(first!==cuts(w)[0])throw Error("boundary mismatch");
  if(first)closures++;
 }
 return {checks:n,closures,strictDominance,equal,contradictionAt6,contradictionAt9};
}
console.log(JSON.stringify(audit(),null,2));