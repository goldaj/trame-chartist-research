// Align proportions in a Stern–Brocot tree, compare the first divergent branch.
function branches(v,n,k){
 let a=0,b=1,c=1,d=1,s=[];
 for(let i=0;i<k;i++){
  const u=a+c,w=b+d,sign=Math.sign(v*w-n*u);s.push(sign);
  if(!sign)break;
  if(sign<0){c=u;d=w;}else{a=u;b=w;}
 }
 return s;
}
function close(w){
 let u=1,v=1,ready=false,first=0,root=0;
 for(let j=0;j<w.length;j++){
  const a=w[j];u+=(a>>1);v+=(a&1);
  const x=branches(u,j+3,4),y=branches(v,j+3,4);
  if(!root&&x[0]!==y[0])root=j+1;
  if(j<2)continue;
  if(!x[0]||x[0]!==y[0]){ready=false;continue;}
  const eq=x.join()===y.join();
  if(!first&&ready&&!eq)first=j+1;
  ready=eq;
 }
 return [first,root];
}
function audit(){
 let n=0,f=0,requires_nonroot=0,fixture=null,by={};
 for(let k=3;k<=8;k++){
  const seen=new Map();let cnt=0;
  for(let j=0;j<4**k;j++){
   const w=j.toString(4).padStart(k,'0').split('').map(Number),z=close(w);n++;
   f+=!!z[0];cnt+=!!z[0];requires_nonroot+=z[0]&&(!z[1]||z[1]>z[0])?1:0;
   if(close(w.map(d=>3-d)).some((x,i)=>x!==z[i]))throw Error('sign asymmetry');
   if(k<=5)for(let l=0;l<=k;l++)if(close(w.slice(0,l)).some((a,i)=>a!==(z[i]<=l?z[i]:0)))throw Error('repaint');
   const key=[w[0],w.at(-1),...[0,1,2,3].map(d=>w.filter(a=>a===d).length),z[1]].join(',');
   const p=seen.get(key);
   if(p&&p.z[0]!==z[0]&&!fixture)fixture={a:p,b:{w,z}};
   if(!p)seen.set(key,{w,z});
  }
  by[k]=cnt;
 }
 if(!fixture||!requires_nonroot)throw Error('alias');
 return {n,f,requires_nonroot,by,fixture};
}
if(typeof process!=="undefined")console.log(JSON.stringify(audit(),null,2));
