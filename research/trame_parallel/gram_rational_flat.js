function grid(k){
 const a=[];function go(p,q,r,s,d){if(!d)return;const u=p+r,v=q+s;go(p,q,u,v,d-1);a.push([u,v]);go(u,v,r,s,d-1);}
 go(0,1,1,1,k);return a;
}
function tree(x,y,k){
 let p=0,q=1,r=1,s=1,o=[];
 for(let d=0;d<k;d++){const u=p+r,v=q+s,z=Math.sign(x*v-y*u);o.push(z);if(!z)break;if(z<0){r=u;s=v;}else{p=u;q=v;}}
 return o.join(',');
}
function run(){
 const out={};
 for(const k of [1,2,3,4,5,6]){
  const g=grid(k),a=new Map(),b=new Map();let n=0;
  if(g.some(([u,v],i)=>i&&u*g[i-1][1]<=v*g[i-1][0]))throw Error('bad ordering');
  for(let q=2;q<=180;q++)for(let p=1;p<q;p++){
   const x=tree(p,q,k),y=g.map(([u,v])=>Math.sign(p*v-q*u)).join(',');
   n++;if(a.has(x)&&a.get(x)!==y||b.has(y)&&b.get(y)!==x)throw Error('not bijective');
   a.set(x,y);b.set(y,x);
  }
  out[k]={n,cutoffs:g,paths:a.size};
 }
 return out;
}
if(typeof process!=="undefined")console.log(JSON.stringify(run(),null,2));
