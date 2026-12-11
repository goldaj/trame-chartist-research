function integrate(d,h){let pos=0,clock=0,a=0;for(let i=0;i<d.length;i++){a+=(2*pos+d[i])*h[i];pos+=d[i];clock+=h[i];}return a-pos*clock;}
function combine(d,h,n,shift){
 const D=[],W=[];let a=0;
 for(let b=3+shift;b<n+3+shift;b+=3){
  const k=Math.min(b,n);
  if(k<=a)break;
  let dd=0,hh=0;for(let i=a;i<k;i++){dd+=d[i];hh+=h[i];}
  D.push(dd);W.push(hh);a=k;
 }
 return integrate(D,W);
}
function classify(w){
 let t=[0,0,0,0,0],seen=false;
 const d=w.map(v=>v<2?-1:1),h=w.map(v=>1+2*(v%2));
 for(let n of [6,9]){
  const fine=integrate(d.slice(0,n),h.slice(0,n));if(!fine)continue;
  const g=[-1,0,1].map(s=>combine(d,h,n,s));
  const mask=g.map(a=>a*fine<0);
  if(!t[0]&&mask.every(Boolean))t[0]=n;
  if(!t[1]&&mask[1])t[1]=n;
  if(!t[2]&&mask.some(Boolean))t[2]=n;
  if(!t[3]&&mask.filter(Boolean).length>=2)t[3]=n;
  if(!t[4]&&g.every(a=>a!==0)&&g.some(a=>a>0)&&g.some(a=>a<0))t[4]=n;
 }
 return t;
}
function sweep(){
 const ks=["unanimous","center","any","majority","phase_conflict"],n=4**9,counts={words:n};ks.forEach(k=>counts[k]=0);
 const moved={};ks.forEach(k=>moved[k]=0);
 const times={};const examples={};
 for(let a=0;a<n;a++){
  const w=Array.from({length:9},(_,i)=>(a>>(2*i))&3),z=classify(w);
  z.forEach((v,i)=>{if(v)counts[ks[i]]++;if(v!==z[1])moved[ks[i]]++;});
  if(z[0])times[z[0]]=(times[z[0]]??0)+1;
  if(z[1]&&!z[0])examples.center_only_vs_consensus??=w;
  if(z[2]&&!z[1])examples.off_center_only??=w;
 }
 return {counts,moved,times,examples};
}
console.log(JSON.stringify(sweep(),null,2));