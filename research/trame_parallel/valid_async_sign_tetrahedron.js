const atoms=[[1,1,1],[1,-1,-1],[-1,1,-1],[-1,-1,1]];
function test(a,b,c,x,y,z){
 const A=a*b*c,X=x*b*c,Y=y*a*c,Z=z*a*b;
 const weight=atoms.map(([s,t,u])=>A+s*X+t*Y+u*Z);
 const tet=Math.min(...weight)>=0;
 if(weight.reduce((p,q)=>p+q)!==4*A)throw Error("weights");
 const delta=A*A+2*x*y*z*A-X*X-Y*Y-Z*Z;
 if(tet&&delta<0)throw Error("PSD necessity violated");
 return [tet,delta,weight];
}
function audit(){
 let n=0,allPos=0,psdNotTet=0,strict=0,ten={},e=null;
 for(let a=2;a<=8;a++)for(let b=2;b<=8;b++)for(let c=2;c<=8;c++)for(let x=-a;x<=a;x+=2)for(let y=-b;y<=b;y+=2)for(let z=-c;z<=c;z+=2){
  n++;
  const [yes,det,w]=test(a,b,c,x,y,z);
  if(!yes&&det>=0){
   psdNotTet++;if(det>0)strict++;
   if(Math.min(x,y,z)>0){allPos++;e??={n:[a,b,c],p:[x,y,z],w,det};}
   ten[a+b+c]=(ten[a+b+c]??0)+1;
  }
 }
 return{classes:n,psdNotTet,allPositive:allPos,strictPsdNotTet:strict,budgetDistribution:ten,example:e};
}
console.log(JSON.stringify(audit(),null,2));