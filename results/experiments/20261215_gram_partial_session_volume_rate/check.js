console.log(JSON.stringify((()=>{
const bounds=(d,w)=>[Math.max(1,d-w),Math.min(60,d+w)];
const comp=(a,b,c,d)=>Math.sign(a*d-c*b);
const val=(v,a,u,b)=>{
 if(comp(v,a[1],u,b[0])>0)return 1;
 if(comp(v,a[0],u,b[1])<0)return -1;
 if(a[0]===a[1]&&b[0]===b[1]&&comp(v,a[0],u,b[0])===0)return 0;
 return null;
};
let out={};let demo=null;
for(let w of [0,5,15]){
 let n=0,cert=0,wrong=0,nominal=0,central=0,inv=0,midFalseDirection=0,casesWrongCertified=0;
 for(let a of [15,30,45,60])for(let b of [15,30,45,60])for(let p=1;p<=6;p++)for(let q=1;q<=6;q++){
  const V=a*p,U=b*q,t=Math.sign(p-q),I=bounds(a,w),J=bounds(b,w), z=val(V,I,U,J);
  const x=Math.sign(V-U),m=comp(V,I[0]+I[1],U,J[0]+J[1]);
  n++;cert+=z!==null;wrong+=z!==null&&z!==t;nominal+=x!==t;central+=m!==t;
  midFalseDirection+=m!==0&&m!==t;inv+=x*t===-1;casesWrongCertified+=z!==null&&x!==t;
  const set=new Set();
  for(let i=I[0];i<=I[1];i++)for(let j=J[0];j<=J[1];j++)set.add(comp(V,i,U,j));
  if((z!==null)!==(set.size===1)||(z!==null&&!set.has(z)))throw Error('borne non exacte');
  if(w>0&&z!==null&&val(V,bounds(a,w===15?5:0),U,bounds(b,w===15?5:0))!==z)throw Error('certificat inventé');
  if(w===15&&z!==null&&x*t===-1&&!demo)demo={V,U,I,J,signNominal:x,trueIntensity:t};
 }
 out[w]={n,certified:cert,uncertain:n-cert,certifiedWrong:wrong,nominalWrong:nominal,nominalStrictReversals:inv,centralWrong:central,centralFalseDirectional:midFalseDirection,certifiedWhereNominalWrong:casesWrongCertified};
}
return {out,demo};
})(),null,2));
