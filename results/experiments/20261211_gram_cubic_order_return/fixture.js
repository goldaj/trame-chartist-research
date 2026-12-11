function run(){
 const W=10;
 // (a,b) are displacements; (d,e) second order; f third order.
 // Right-multiply by I ± (E12+E34), or I ± E23.
 const letters=['A+','A-','B+','B-'];
 let count=0,plus=0,minus=0,lower=0,balanced=0,visited=0;
 const hist={},states={},path=[];let witness=null;
 function visit(n,a,b,d,e,f,hit1,hit2){
  visited++;
  if(n>0&&a===0&&b===0){
   if(!hit1){hit1=true;balanced+=4**(W-n);}
   if(d===0&&e===0){
    if(!hit2){hit2=true;lower+=4**(W-n);}
    if(f!==0){
     const m=4**(W-n);count+=m;hist[n]=(hist[n]??0)+m;
     states[f]=(states[f]??0)+m;
     if(f>0)plus+=m;else minus+=m;
     if(witness===null)witness={path:[...path],a,b,d,e,f};
     return;
    }
   }
  }
  if(n===W)return;
  for(let j=0;j<4;j++){
   const s=(j%2)?-1:1;
   path.push(letters[j]);
   if(j<2)visit(n+1,a+s,b,d,e+b*s,f+d*s,hit1,hit2);
   else visit(n+1,a,b+s,d+a*s,e,f,hit1,hit2);
   path.pop();
  }
 }
 visit(0,0,0,0,0,0,false,false);
 return {W,words:4**W,visited,count,plus,minus,hist,states,balanced,lower,witness};
}
console.log(JSON.stringify(run()));
