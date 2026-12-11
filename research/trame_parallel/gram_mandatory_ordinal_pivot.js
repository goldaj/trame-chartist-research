function run(){
function order(x,sgn){
 const n=x.length,L=Array(n).fill(1),R=Array(n).fill(1);
 for(let i=0;i<n;i++)for(let j=0;j<i;j++)if(sgn*(x[i]-x[j])>0)L[i]=Math.max(L[i],L[j]+1);
 for(let i=n-1;i>=0;i--)for(let j=i+1;j<n;j++)if(sgn*(x[j]-x[i])>0)R[i]=Math.max(R[i],R[j]+1);
 const max=Math.max(...L);let may=0;
 for(let i=0;i<n;i++)if(L[i]+R[i]-1===max)may|=2**i;
 return [max,may];
}
function inspect(x){
 const [a,A]=order(x,1),[b,B]=order(x,-1),hit=A&B;
 if(a<3||b<3||!hit||(hit&(hit-1)))return [0,0,0];
 const k=Math.log2(hit),z=x.filter((_,i)=>i!==k);
 return [k+1,+(order(z,1)[0]<a),+(order(z,-1)[0]<b)];
}
const C={words:4**7,possible:0,necessary:0,optional:0,necessary_first_later:0,witness:null};
for(let n=0;n<C.words;n++){
 let k=n;const s=Array.from({length:7},()=>{const v=k%4;k=Math.floor(k/4);return v;});
 let p=0,q=0;
 for(let end=5;end<=s.length;end++){
   const x=s.slice(0,end),z=inspect(x),r=inspect(x.map(v=>3-v));
   if(z[0]!==r[0]||z[1]!==r[2]||z[2]!==r[1])throw Error("sign reversal");
   if(!z[0])continue;
   if(!p){
     p=end;
     if(!C.witness&&z[1]+z[2]<2)C.witness={x,pivot:z[0],necessary_up:!!z[1],necessary_down:!!z[2]};
   }
   if(z[1]&&z[2]&&!q)q=end;
 }
 C.possible+=+(p>0);C.necessary+=+(q>0);C.optional+=+(p>0&&!q);C.necessary_first_later+=+(p>0&&q>p);
}
if(!C.witness)throw Error("missing counterexample");
const x=C.witness.x,k=C.witness.pivot-1;
function exact(sgn){
  const paths=[];let max=0;
  for(let m=1;m<2**x.length;m++){
    const v=x.map((_,i)=>i).filter(i=>m&(2**i));
    if(v.some((j,i)=>i&&sgn*(x[j]-x[v[i-1]])<=0))continue;
    if(v.length>max){max=v.length;paths.length=0;}
    if(v.length===max)paths.push(v);
  }
  return {length:max,all:paths.length,through:paths.filter(v=>v.includes(k)).length};
}
C.witness.up=exact(1);C.witness.down=exact(-1);
if(C.witness.up.through!==C.witness.up.all||!(C.witness.down.through>0&&C.witness.down.through<C.witness.down.all))throw Error("brute force disagrees");
return C;
}
console.log(JSON.stringify(run(), null, 2));
