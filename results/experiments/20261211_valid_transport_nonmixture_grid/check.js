const H=[];
for(let i=0;i<4;i++)for(let j=0;j<4;j++)if(i!==j){const q=[1,1,1,1];q[i]=2;q[j]=0;H.push(q);}
for(let i=0;i<4;i++){const q=[0,0,0,0];q[i]=4;H.push(q);}
const T=H.map(h=>[h[0],h[0]+h[1],h[0]+h[1]+h[2]]);
const norm=x=>x.reduce((p,q)=>p+Math.abs(q),0);
function route(w,mode='main'){
 const a=T[w[0]],b=T[w[1]],d=b.map((v,i)=>v-a[i]),L=norm(d);
 if(!L)return [0,0,0,0];
 for(let i=2;i<4;i++){
  const z=T[w[i]],x=z.map((v,j)=>v-a[j]),y=b.map((v,j)=>v-z[j]),n=norm(x),m=norm(y);
  if(!n||!m)continue;
  const det=Math.abs(d[0]*x[1]-d[1]*x[0])+Math.abs(d[0]*x[2]-d[2]*x[0])+Math.abs(d[1]*x[2]-d[2]*x[1]);
  const excess=n+m-L,mean=x.reduce((p,q)=>p+q,0),bet=d.reduce((p,q)=>p+q,0);
  const close=mode==='linear'?(!excess&&!det):mode==='geo'?(!excess):mode==='mean'?(mean>Math.min(0,bet)&&mean<Math.max(0,bet)):(!excess&&det>0);
  if(close)return [i+1,det,n,m];
 }
 return [0,0,0,0];
}
const ALL=[];for(let i=0;i<=4;i++)for(let j=0;j<=4-i;j++)for(let k=0;k<=4-i-j;k++)ALL.push([i,j,k,4-i-j-k]);
const F=ALL.map(h=>[h[0],h[0]+h[1],h[0]+h[1]+h[2]]);
function common(a,b,z){
 const d=b.map((y,i)=>y-a[i]),x=z.map((y,i)=>y-a[i]);
 const interior=x.some(y=>y!==0)&&x.some((y,i)=>y!==d[i]);
 const corridor=interior&&x.every((y,i)=>y>=Math.min(0,d[i])&&y<=Math.max(0,d[i]));
 if(!corridor)return 0;
 const j=d.findIndex(y=>y!==0);
 return x.every((y,i)=>y*d[j]===x[j]*d[i])?1:2;
}
const gcd=(a,b)=>b?gcd(b,a%b):a;
function test(){
 let pairs=0,triples=0,linear=0,notLinear=0,pairsWithLinear=0,restrictedLinear=0,expected=0,witness=null;
 for(const a of F)for(const b of F){
  const d=b.map((x,i)=>Math.abs(x-a[i]));if(!d.some(Boolean))continue;pairs++;
  let n=0;
  for(const z of F){triples++;const m=common(a,b,z);n+=m===1;linear+=m===1;notLinear+=m===2;
   if(m===1&&!witness)witness={a,b,z};
  }
  const k=d.reduce(gcd,0);expected+=k-1;pairsWithLinear+=n>0;if(n!==k-1)throw Error('gcd');
 }
 for(const a of T)for(const b of T)for(const z of T)restrictedLinear+=common(a,b,z)===1;
 return {pairs,triples,linear,notLinear,pairsWithLinear,restrictedLinear,expected,witness};
}
console.log(JSON.stringify(test(),null,2));
