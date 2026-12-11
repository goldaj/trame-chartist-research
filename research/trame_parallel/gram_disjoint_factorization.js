function factor(x,m){
 const types=[2,3,5];const ways=[];
 for(let a=0;a<=x/2;a++)for(let b=0;b<=(x-2*a)/3;b++){
  const r=x-2*a-3*b;if(r%5)continue;
  const s=(a?1:0)|(b?2:0)|(r?4:0);if(!s||(s&m)!==s)continue;
  ways.push(s);
 }
 let disjoint=false;
 for(let a of ways)for(let b of ways)if(!(a&b))disjoint=true;
 return [ways.length,disjoint];
}
function sweep(){
 const W=7,panel=Array.from({length:22},(_,x)=>Array.from({length:8},(_,m)=>factor(x,m)));
 const counts={words:6**W,main:0,plain:0,distinct:0,plain_without_main:0,later:0,not_static:0};const diag={};const examples={};
 function cuts(w){
  let x=0,m=0,k=0,p=0,s=0;
  for(let i=0;i<w.length;i++){
   const a=w[i];if(a<3)m|=1<<a;else x+=a-2;
   if(!p&&panel[x][m][0]>=2)p=i+1;
   if(!k&&panel[x][m][1])k=i+1;
   if(!s&&panel[x][7][1])s=i+1;
  }
  return [k,p,s];
 }
 for(let z=0;z<6**W;z++){
  let n=z;const w=Array.from({length:W},()=>{const v=n%6;n=(n-v)/6;return v});
  const [k,p,s]=cuts(w);
  if(p)counts.plain++;if(k){
   counts.main++;diag[k]=(diag[k]??0)+1;
   if(k!==s){counts.not_static++;examples.static??=w;}
   if(k>p){counts.later++;examples.later??=w;}
   if(!p||p>k||!s||s>k)throw Error("monotonic comparator");
  }
  if(p&&!k){counts.plain_without_main++;examples.common??=w;}
  if(p!==k)counts.distinct++;
 }
 return {counts,diag,examples};
}
console.log(JSON.stringify(sweep(),null,2));