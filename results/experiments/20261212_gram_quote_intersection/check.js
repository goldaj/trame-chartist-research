const quotes=[];
for(let b=0;b<=3;b++) for(let a=b;a<=3;a++) quotes.push([b,a]);
function sign(q,a){return q[0]>a[1]?1:q[1]<a[0]?-1:0}
function split(path,contract){
  let anchor=path[0], segment=[path[0]], out=[];
  for(let i=1;i<path.length;i++){
    const q=path[i], s=sign(q,anchor);
    if(s){
      if(!segment.some(old=>sign(q,old)===s))throw Error("missing certificate");
      out.push([i,s]); anchor=q;segment=[q];
    }else{
      segment.push(q);
      if(contract)anchor=[Math.max(anchor[0],q[0]),Math.min(anchor[1],q[1])];
    }
  }
  return out;
}
const stats={paths:0,fixed:0,intersection:0,identical:0,extra:0,fewer:0,intersectionPreviousStrict:0,fixedPreviousStrict:0};
let counterDifferent,counterLast;
const equal=(a,b)=>JSON.stringify(a)===JSON.stringify(b);
for(const a of quotes)for(const b of quotes)for(const c of quotes)for(const d of quotes){
  const p=[a,b,c,d], f=split(p,false), g=split(p,true);
  stats.paths++;stats.fixed+=f.length;stats.intersection+=g.length;
  stats.identical+=Number(equal(f,g));stats.extra+=Number(g.length>f.length);stats.fewer+=Number(g.length<f.length);
  for(const [key,ev] of [["fixedPreviousStrict",f],["intersectionPreviousStrict",g]])
    stats[key]+=ev.filter(([i,s])=>sign(p[i],p[i-1])===s).length;
  for(let k=1;k<=4;k++){
    const pref=p.slice(0,k);
    if(!equal(split(pref,false),f.filter(([i])=>i<k))||!equal(split(pref,true),g.filter(([i])=>i<k)))throw Error("suffix leak");
    if(!equal(split(pref,false),split(pref,true))&&(!counterDifferent||k<counterDifferent.length))counterDifferent=pref;
    if(g.some(([i,s])=>i<k&&sign(p[i],p[i-1])!==s)&&(!counterLast||k<counterLast.length))counterLast=pref;
  }
}
console.log(JSON.stringify({stats,counterDifferent,counterLast},null,2));