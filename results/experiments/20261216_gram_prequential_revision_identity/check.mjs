const assert=x=>{if(!x)throw Error("assertion failed")};
function replay(p){
 let log=[], latest=new Map,ratings=new Map;
 let packets=p.slice().sort((a,b)=>a.t-b.t||a.version-b.version);
 let cur=0,pseudo=0,n=0,scoreUp=0;
 let firstForecast=new Map;
 for(let t=0;t<=10;t++){
  while(cur<packets.length&&packets[cur].t<t){
   const z=packets[cur++];assert(firstForecast.has(z.id));
   n++;pseudo+=z.y;
   let old=latest.get(z.id);
   if(!old){ratings.set(z.id,Number(firstForecast.get(z.id)===z.y));latest.set(z.id,z);}
   else if(z.version>old.version)latest.set(z.id,z);
  }
  scoreUp=[...latest.values()].reduce((z,x)=>z+x.y,0);
  const a=Number(2*scoreUp>latest.size),b=Number(2*pseudo>n);
  firstForecast.set(t,a);
  log.push({t,a,b,unique:latest.size,packets:n,rating:[...ratings]});
 }
 return log;
}
function make(y,flip,d,after){
 let p=[];
 for(let id=0;id<4;id++){
  const t=id+1,value=(y>>id)&1,f=(flip>>id)&1;
  p.push({id,t,version:0,y:value},{id,t:t+(after?d+1:0),version:0,y:value});
  if(f)p.push({id,t:t+d,version:1,y:1-value});
 }
 return p;
}
function run(){
 let n=0,prefix=0,inflated=0,different=0,fixture;
 for(let y=0;y<16;y++)for(let f=0;f<16;f++)for(let d=1;d<=3;d++)for(let k=0;k<2;k++){
  const p=make(y,f,d,k),r=replay(p);n++;
  const z=r.at(-1);assert(z.unique===4&&z.rating.length===4);
  inflated+=z.packets>z.unique;
  if(r.some(x=>x.a!==x.b)){different++;if(!fixture)fixture={p,r:r.find(x=>x.a!==x.b)};}
  for(let t=0;t<=10;t++){
   const q=p.map(x=>x.t>=t?{...x,y:1-x.y}:x);
   const v=replay(q);
   assert(JSON.stringify(r.slice(0,t+1))===JSON.stringify(v.slice(0,t+1)));prefix++;
  }
 }
 return {cases:n,prefix,inflated,different,fixture};
}
console.log(JSON.stringify(run(),null,2));
