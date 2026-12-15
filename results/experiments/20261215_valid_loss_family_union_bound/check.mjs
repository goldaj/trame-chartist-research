import fs from "node:fs";
function bound(data) {
 const tol=1e-10, close=(x,y)=>Math.abs(x-y)<tol;
 const weight=(a,b,n,m)=>a/(2*n)+b/(2*m);
 function pop(x){let n=0;while(x){x&=x-1;n++}return n}
 for(let i=0;i<8;i++)for(let j=0;j<8;j++)for(let k=0;k<8;k++){let ns=[i,j,k].map(pop), u=pop(i|j|k);if(u<Math.max(...ns)||u>Math.min(3,ns.reduce((a,b)=>a+b,0)))throw Error("union")}
 let out={};
 for(const [year,f] of Object.entries(data.results)){
 const base=f.scores.TWIN.ba, arms=Object.entries(f.scores).filter(([a])=>a!=="TWIN"), configs=[];
 for(let n=1;n<=f.n/2;n++){
  let m=f.n-n;
  for(let ca=0;ca<=n;ca++){
   let cb=Math.round((base-ca/(2*n))*2*m);
   if(cb<0||cb>m||!close(weight(ca,cb,n,m),base))continue;
   const opts=arms.map(([name,s])=>{
    let o=[];for(let r=0;r<=s.repaired;r++)for(let h=0;h<=s.harmed;h++){
     let rb=s.repaired-r,hb=s.harmed-h;
     if(r>n-ca||rb>m-cb||h>ca||hb>cb)continue;
     if(close(weight(ca+r-h,cb+rb-hb,n,m),s.ba))o.push([r,rb]);
    }
    return o;
   });
   for(const a of opts[0])for(const b of opts[1])for(const c of opts[2]){
    const lo=base+weight(Math.max(a[0],b[0],c[0]),Math.max(a[1],b[1],c[1]),n,m);
    const hi=base+weight(Math.min(n-ca,a[0]+b[0]+c[0]),Math.min(m-cb,a[1]+b[1]+c[1]),n,m);
    if(lo+tol<Math.max(base,...arms.map(([,s])=>s.ba))||hi+tol<lo||hi>1+tol)throw Error("bound");
    configs.push({n,m,ca,cb,repairs:[a,b,c],lo,hi});
   }
  }
 }
 if(!configs.length)throw Error("no feasible configuration");
 out[year]={min:Math.min(...configs.map(c=>c.lo)),max:Math.max(...configs.map(c=>c.hi)),count:configs.length,classes:[...new Set(configs.map(c=>c.n+"/"+c.m))],base};
 }
 return out;
}

console.log(JSON.stringify(bound(JSON.parse(fs.readFileSync(process.argv[2],"utf-8"))),null,2));
