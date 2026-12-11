function run(){
function test(w,fast=3,slow=5){
 let a=0,b=0,ia=0,ib=0,old=0,k=0,noGuard=0,seq=[];
 for(let i=0;i<w.length;i++){
  a+=w[i];b+=w[i];
  if(Math.abs(a)>=fast){a=0;ia=i+1;}
  if(Math.abs(b)>=slow){
   const q=Math.sign(a*b), age=i+1-ia;
   seq.push({i:i+1,signedFast:a,signedSlow:b,fastAge:age,slowAge:i+1-ib,relation:q});
   if(!noGuard&&q<0)noGuard=i+1;
   if(!k&&old>0&&q<0)k=i+1;
   old=q;b=0;ib=i+1;
  }
 }
 return {k,noGuard,seq};
}
let closes=0,unguarded=0,unit=0,hist={},witness=null;
const vals=[-2,-1,1,2];
for(let z=0;z<4**9;z++){
 const w=Array.from({length:9},(_,i)=>vals[(z>>(i*2))&3]),r=test(w),u=test(w,2,5);
 if(r.k){closes++;hist[r.k]=(hist[r.k]??0)+1;if(witness===null)witness={w:w.slice(0,r.k),seq:r.seq.filter(e=>e.i<=r.k)};}
 unguarded+=r.noGuard>0;unit+=u.noGuard>0;
}
return {words:4**9,closes,unguarded,unit,hist,witness};
}
console.log(JSON.stringify(run()));
