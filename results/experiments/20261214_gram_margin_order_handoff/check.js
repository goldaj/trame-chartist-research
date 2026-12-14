const A=[null,[-2,-2],[-2,0],[0,0],[0,2],[2,2]];
function strict(Q){const live=Q.map((x,j)=>[x,j]).filter(([x,j])=>x!==null);if(live.length<2)return -1;
 for(const [x,j] of live)if(live.every(([y,k])=>j===k||x[0]>y[1]))return j;return -1}
function middle(Q){const live=Q.map((x,j)=>[x,j]).filter(([x,j])=>x!==null);if(live.length<2)return -1;let top=Math.max(...live.map(([x])=>x[0]+x[1]));const keys=live.filter(([x])=>x[0]+x[1]===top);return keys.length===1?keys[0][1]:-1}
function parse(path,rule=strict){
 let a=-1,out=[];
 for(let i=0;i<path.length;i++){
  const p=path[i];
  const w=rule(p);let kind='hold';
  if(w!==-1&&w!==a){kind=a===-1?'first':'switch';a=w}
  else if(w===-1&&(a===-1||p[a]===null)){kind='unknown';a=-1}
  out.push({i,choice:a,kind,cert:w>=0})
 }
 return out
}
let cases=0,pre=0,cert=0,mid=0,witness=null,sw=0;
const wire=JSON.stringify;
const samples=Array.from({length:216},(_,z)=>[A[z%6],A[Math.floor(z/6)%6],A[Math.floor(z/36)%6]]);
for(const p of samples){
 const x=strict(p),m=middle(p);cases++;cert+=+(x!==-1);mid+=+(m!==-1);
 for(let j=0;j<3;j++)if(p[j]){
  const wider=p.map((q,i)=>i===j?[q[0]-1,q[1]+1]:q);
  const a=strict(wider);if(a!==-1&&a!==x)throw Error('widening');
 }
 if(!witness&&x===-1&&m!==-1)witness=p;
}
for(const p of samples)for(const q of samples){
 const r=[p,q],x=parse(r),perm=[1,2,0],inv=[2,0,1],p2=parse(r.map(z=>perm.map(j=>z[j])));
 if(wire(x)!==wire(p2.map(t=>({...t,choice:t.choice>=0?perm[t.choice]:-1}))))throw Error('permutation');
 for(let i=0;i<=2;i++){if(wire(parse(r.slice(0,i)))!==wire(x.slice(0,i)))throw Error('prefix');pre++;}
 sw+=+(x[1].kind==='switch');
}
console.log(wire({cases,pre,cert,mid,switches:sw,witness}));

