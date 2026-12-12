function read(x,v){
 let seen=new Set(),a=[];
 for(let i=0;i<x.length;i++){
    a.push(!seen.has(x[i]));seen.add(x[i]);
 }
 return a;
}
const groups=new Map();
let n=0,prefix=0,example=null;
for(let w=0;w<81;w++)for(let q=0;q<64;q++){
 const x=[0,...Array.from({length:4},(_,j)=>Math.floor(w/3**j)%3-1),0];
 const v=Array.from({length:6},(_,j)=>1+(q>>j&1));
 const marks=read(x,v);
 for(let k=1;k<=6;k++){
    if(JSON.stringify(read(x.slice(0,k),v.slice(0,k)))!==JSON.stringify(marks.slice(0,k)))throw Error("prefix");
    prefix++;
 }
 const key=[-1,0,1].map(q=>{
    const z=v.filter((_,i)=>x[i]===q).sort();
    return z.join(".");
 }).join("|");
 const mass=v.reduce((z,p,i)=>z+(marks[i]?p:0),0);
 const signed=v.reduce((z,p,i)=>z+(marks[i]?p*x[i]:0),0);
 let g=groups.get(key);
 if(!g){g={mass:new Set(),signed:new Set(),first:{x,v,mass,signed}};groups.set(key,g);}
 else if(!example&&g.first.mass!==mass)example=[g.first,{x,v,mass,signed}];
 g.mass.add(mass);g.signed.add(signed);n++;
}
console.log(JSON.stringify({n,prefix,groups:groups.size,ambMass:[...groups.values()].filter(g=>g.mass.size>1).length,
 ambSigned:[...groups.values()].filter(g=>g.signed.size>1).length,example}));
