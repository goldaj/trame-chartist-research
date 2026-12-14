const A=[-2,-1,0,1,2],R=n=>Array.from({length:n},(_,i)=>i);
const bank=R(5**4).map(n=>R(4).map(()=>{let x=A[n%5];n=Math.floor(n/5);return x;}));
const center=x=>{let s=x.reduce((a,b)=>a+b);return x.map(v=>4*v-s);};
function area(x,y){
 let a=0;
 for(let i=0;i<4;i++)for(let j=i+1;j<4;j++)a+=x[i]*y[j]-x[j]*y[i];
 return a;
}
function det(x,y){return (x[0]+x[1])*(y[1]+y[2])-(y[0]+y[1])*(x[1]+x[2]);}
const rot=x=>[...x.slice(1),x[0]],abs=x=>x.reduce((s,v)=>s+Math.abs(v),0);
const check=(x,s)=>{if(!x)throw Error(s)};
let n=0,nonzero=0,normChanged=0,fixture=null;
for(let a of bank)for(let b of bank){
 let x=center(a),y=center(b),z=x.map((v,i)=>v+(i%2===0?4:-4));
 let f=area(x,y);
 check(f===det(x,y)&&f===area(rot(x),rot(y))&&f===-area(x.slice().reverse(),y.slice().reverse()),"quotient");
 check(f===area(z,y),"alternance invariant");
 n++;nonzero+=+(f!==0);
 if(f&&abs(x)!==abs(z)){
   normChanged++;
   if(!fixture)fixture={a,b,alternated:a.map((v,i)=>v+(i%2===0?1:-1)),area_scaled16:f,norm_original:abs(x)*abs(y),norm_alternated:abs(z)*abs(y)};
 }
}
console.log(JSON.stringify({pairs:n,nonzero,normChanged,fixture},null,2));
