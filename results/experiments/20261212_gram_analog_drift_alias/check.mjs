function gcd(a,b){return b===0?Math.abs(a):gcd(b,a%b);}
function token(r){
 const n=r.length, net=r.reduce((a,b)=>a+b,0),den=r.reduce((a,b)=>a+Math.abs(b),0);
 if(!den) return null;
 let sum=0;
 const k=r.slice(0,-1).map((v,i)=>{sum+=v;const p=sum*n-net*(i+1),q=n*den,g=gcd(p,q);return p/g+'/'+q/g;});
 return {k,net,den};
}
const raw=[],words=[];for(let a=-3;a<=3;a++)for(let b=-3;b<=3;b++)for(let c=-3;c<=3;c++)for(let d=-3;d<=3;d++){
 const r=[a,b,c,d],z=token(r);if(z)words.push({...z,r});
}
for(const basis of [z=>z.k.join(','),z=>z.k[1],z=>z.k.join(',')+':'+Math.sign(z.net)]){
 const m=new Map();for(let z of words){const k=basis(z);m.set(k,[...(m.get(k)||[]),z]);}
 let n=0,w=0,op=0,opw=0;for(let seq of m.values()){
  const S=new Set(seq.map(z=>Math.sign(z.net)));
  if(S.size>1){n++;w+=seq.length;}
  if(S.has(1)&&S.has(-1)){op++;opw+=seq.length;}
 }
 raw.push([m.size,n,w,op,opw]);
}
const rep=(x)=>Array.from({length:12},()=>x).flat(),x=token(rep([3,-1])),y=token(rep([1,-3]));
if(x.k.join()!==y.k.join()||x.net!==-y.net||x.den!==y.den)throw Error('fixture');
console.log({words:words.length,raw,fixture:[x.net,y.net,x.den]});