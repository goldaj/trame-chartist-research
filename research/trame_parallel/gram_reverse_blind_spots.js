// Exact zero-weight mirror slots and resulting single-mismatch aliases.
function pow(k,m) {let x=1;while(k-->0)x=x*3%m;return x;}
function order(m) {let x=1;for(let i=1;i<=m;i++){x=x*3%m;if(x===1)return i;}throw Error('order');}
function diff(w,m) {return (w.reduce((s,z,i)=>s+z*(pow(i,m)-pow(w.length-1-i,m)),0)%m+m)%m;}
function audit(){
 const out={};
 for(const m of [5,7,35,77]){
  const o=order(m),by={},first=null;let cases=0,miss=0,example=null;
  for(let n=3;n<=24;n++)for(let i=0;i<Math.floor(n/2);i++){
   const j=n-1-i;const base=Array(n).fill(1);
   if((j-i)%o===0)by[n]=(by[n]??0)+1;
   for(const u of [0,1,2])for(const v of [0,1,2]){
    if(u===v)continue;
    const w=base.slice();w[i]=u;w[j]=v;
    const h=(diff(w,m)===0);
    if(h!==((j-i)%o===0)&&m===35)throw Error('alias 35');
    if(h!==((j-i)%o===0)&&m===77)throw Error('alias 77');
    cases++;if(h){miss++;if(!example)example={w,i,j};}
   }
  }
  out[m]={order:o,by,cases,miss,example};
 }
 if(out[35].example.w.length!==13||out[77].miss!==0)throw Error('wrong witness');
 return out;
}
if(typeof process!=="undefined")console.log(JSON.stringify(audit(),null,2));
