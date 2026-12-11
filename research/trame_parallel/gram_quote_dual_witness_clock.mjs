function tokenize(x){
 let sign=0,start=0,msg=0,td=-1,tm=-1,done=false;
 const out=[],hist=[0,0,0],quotes=[0,0],tOnly=[],mOnly=[];
 for(let i=0;i<x.length;i++){
  const a=x[i];if(a!==2){
   if(a!==sign||a===0){sign=a;start=i;msg=0;td=-1;tm=-1;done=false;}
   if(a){msg++;quotes[a>0?1:0]++;}
  }
  hist[sign+1]++;
  if(sign){
   if(td<0&&i-start+1===3){td=i;tOnly.push([i,sign]);}
   if(tm<0&&msg===2){tm=i;mOnly.push([i,sign]);}
   if(td>=0&&tm>=0&&!done){out.push([i,sign,Math.sign(td-tm)]);done=true;}
  }
 }
 return {out,hist,quotes,tOnly,mOnly};
}
function run(invert){
 let n=0,emit=0,tdOnly=0,tmOnly=0,by=[0,0,0],m=new Map(),fixture=null;
 for(let j=0;j<4**7;j++){
  let a=invert?4**7-1-j:j,x=[];
  for(let i=0;i<7;i++){x.push(a%4-1);a=Math.floor(a/4);}
  const v=tokenize(x),r=tokenize(x.map(i=>i===2?i:-i));
  const eq=(x,y)=>JSON.stringify(x)===JSON.stringify(y);
  if(!eq(v.out.map(([i,s,z])=>[i,-s,z]),r.out))throw Error("symmetry");
  for(let k=0;k<8;k++)if(!eq(tokenize(x.slice(0,k)).out,v.out.filter(a=>a[0]<k)))throw Error("prefix");
  n++;emit+=v.out.length>0;tdOnly+=v.tOnly.length>0&&!v.out.length;tmOnly+=v.mOnly.length>0&&!v.out.length;
  for(const [,,k] of v.out)by[k+1]++;
  const key=[...v.hist,...v.quotes].join(","),z=String(v.out.map(a=>[a[1],a[2]]));
  if(!m.has(key))m.set(key,new Map());
  if(!m.get(key).has(z))m.get(key).set(z,x);
  if(m.get(key).size>1&&!fixture)fixture=[...m.get(key).values()].slice(0,2).map(x=>({x,...tokenize(x)}));
 }
 return {n,emit,tdOnly,tmOnly,by,groups:m.size,ambiguous:[...m.values()].filter(z=>z.size>1).length,fixture};
}
const a=run(false),b=run(true);for(const k of Object.keys(a).filter(k=>k!=="fixture"))if(String(a[k])!==String(b[k]))throw Error("replay");
console.log(JSON.stringify(a,null,2));