function sets(v){
 let inc=[],dec=[];
 for(let i=0;i<v.length;i++)for(let j=i+1;j<v.length;j++)for(let k=j+1;k<v.length;k++){
  const m=(1<<i)|(1<<j)|(1<<k);
  if(v[i]<v[j]&&v[j]<v[k])inc.push(m);
  if(v[i]>v[j]&&v[j]>v[k])dec.push(m);
 }
 return [inc,dec];
}
function eand(v){
 const [a,b]=sets(v);
 return !!(a.length&&b.length)&&![a,b].some(s=>s.reduce((x,k)=>x&k,-1)!==0);
}
function brute(v){
 return v.length>0&&v.every((_,j)=>sets(v.filter((_,k)=>k!==j)).every(a=>a.length));
}
function d(v){const[a,b]=sets(v);return a.some(x=>b.some(y=>!(x&y)))}
function first(v,f){for(let k=1;k<=v.length;k++)if(f(v.slice(0,k)))return k;return null;}
function* permutations(v,r=[]){
 if(!v.length){yield r;return;}
 for(let i=0;i<v.length;i++)yield*permutations(v.filter((_,j)=>j!==i),r.concat(v[i]));
}
function run(seq){
 let c=[0,0,0,0],f={},p=0,ef=0,df=0;
 for(const v of seq){
   if(eand(v)!==brute(v))throw Error('erasure');
   const j=Number(d(v))*2+Number(eand(v));c[j]++;
   const i=first(v,d),k=first(v,eand);
   if(i!==null&&k!==null){ef+=Number(k<i);df+=Number(i<k);}
   if(!f[j])f[j]=[v,i,k];
   p++;
 }
 return {cases:p,by_DE:c,first_example:f,earlier_E_if_both:ef,earlier_D_if_both:df};
}
const words=Array.from({length:4**7},(_,k)=>Array.from({length:7},(_,j)=>Math.floor(k/4**j)%4));
console.log(JSON.stringify({permutations:run(permutations([0,1,2,3,4,5,6,7])),words:run(words)}));
