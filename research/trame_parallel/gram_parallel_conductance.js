function cut(x,y){
 let a=4,b=4,u=0,v=0,ag=false;
 for(let i=0;i<x.length;i++){
  a=Math.min(a,x[i]);b=Math.min(b,y[i]);u+=6/x[i];v+=6/y[i];
  const q=Math.sign(b-a),p=Math.sign(u-v);
  if(q*p<0&&ag)return [i+1,p];
  if(q*p>0)ag=true;
 }
 return [0,0];
}
function slow(x,y){
 let ag=false; for(let k=1;k<=x.length;k++){
  const a=x.slice(0,k),b=y.slice(0,k), product=c=>c.reduce((x,y)=>x*y,1);
  const c=product(a.concat(b)), v=l=>l.reduce((s,j)=>s+c/j,0);
  const q=Math.sign(Math.min(...b)-Math.min(...a)), p=Math.sign(v(a)-v(b));
  if(q*p<0&&ag)return [k,p];
  if(q*p>0)ag=true;
 }
 return [0,0];
}
function audit(){
 const bins={}, by=new Map();let pair;const n=6, N=3**n, w=i=>Array.from({length:n},(_,k)=>1+(Math.floor(i/3**k)%3));
 for(let i=0;i<N;i++)for(let j=0;j<N;j++){
  const x=w(i),y=w(j),q=cut(x,y);
  if(q.join('')!==slow(x,y).join(''))throw Error('mismatch');
  bins[q]=1+(bins[q]||0);
  const key=x.slice().sort().join('')+'|'+y.slice().sort().join('');
  if(!pair&&by.has(key)&&by.get(key).cut[0]!==q[0])pair=[by.get(key),{x,y,cut:q}];
  if(!by.has(key))by.set(key,{x,y,cut:q});
 }
 return {checks:N*N,bins,pair};
}
if(typeof process!=="undefined")console.log(JSON.stringify(audit(),null,2));
