const dots=(w,x)=>w.reduce((s,n,j)=>s+n*x[j],0);
const both=(w,s)=>[dots(w[0],s[0])+dots(w[1],s[1]),dots(w[0],s[1])+dots(w[1],s[0])];
const flip=x=>x.slice().reverse();
const seen=(a,b)=>a>0&&b>0?1:a<0&&b<0?-1:0;
const sig=x=>seen(...x);
const wire=JSON.stringify;let checks=0,real=0,witness=null;
function w2(q){return [(q%3)-1,(Math.floor(q/3)%3)-1]}
for(let a=0;a<9;a++)for(let b=0;b<9;b++){
 const w=[w2(a),w2(b)];
 for(let q=0;q<256;q++){
  const bit=Array.from({length:8},(_,i)=>(q>>i)&1);
  function pack(indices){
   const z=indices.map(i=>bit[i]).reduce((a,b)=>a+b,0);
   return [indices.length-z,z];
  }
  const s=[[0,2,4,6],[1,3,5,7]].map(pack);
  const x=both(w,s),g=both(flip(w),flip(s)),rev=both(w,flip(s));
  if(wire(g)!==wire(x)||wire(rev)!==wire(flip(x))||sig(x)!==sig(rev))throw Error('symmetry');
  const z=[[0,2,3,6],[1,4,5,7]].map(pack),u=both(w,z);
  if(sig(x)!==sig(u)){
   real++;
   if(!witness)witness={bit,w,stat:s,alt:z,a:x,b:u,old:sig(x),new:sig(u)};
  }
  checks++;
 }
}
if(!witness)throw Error('missing counterexample');
console.log(wire({checks,real,witness}));

