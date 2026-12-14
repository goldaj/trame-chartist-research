function local(s,initial=0){
 let total=initial,min=initial,max=initial,mode=0,turn=initial,start=0,trig=0,out=[];
 for(let i=0;i<s.length;i++){
  total+=s[i];
  if(mode===0){
   min=Math.min(min,total);max=Math.max(max,total);
   if(total-min>=2){mode=1;turn=total;trig=i}
   else if(max-total>=2){mode=-1;turn=total;trig=i}
  }else{
   if(mode*total>mode*turn)turn=total;
   if(mode*(turn-total)>=2){
    out.push({start,i,dir:mode,trig,pull:mode*(turn-total)});
    mode=0;min=max=total;start=i+1;
   }
  }
 }
 return out;
}
function raw(s){let net=0,seen=0,out=[];for(let i=0;i<s.length;i++){net+=s[i];if(seen*net<=-2){out.push(i);seen=net=0}else if(!seen&&Math.abs(net)>=2)seen=Math.sign(net);}return out}
const eq=(a,b)=>JSON.stringify(a)===JSON.stringify(b);let checks=0,cl=0,cr=0;
for(let z=0;z<78125;z++){
 const s=Array.from({length:7},(_,i)=>Math.floor(z/5**i)%5-2),a=local(s);
 if(!eq(a,local(s,37))||!eq(a,local(s.map(x=>-x)).map(x=>({...x,dir:-x.dir}))))throw Error('equivariance');
 for(let i=0;i<8;i++){if(!eq(local(s.slice(0,i)),a.filter(x=>x.i<i)))throw Error('prefix');checks++;}
 if(a.some(x=>x.trig>=x.i||x.pull<2||x.trig<x.start))throw Error('legs');
 if(a.slice(1).some((q,j)=>q.start!==a[j].i+1))throw Error('overlap');
 cl+=+(a.length>0);cr+=+(raw(s).length>0);
}
const drift=Array.from({length:30},(_,i)=>[-2,-2,-2,2,-1][i%5]);
const w={raw:raw(drift).length,local:local(drift).length};if(w.raw||!w.local||local(Array(30).fill(-2)).length)throw Error('witness');
console.log(JSON.stringify({checks,cl,cr,w}));
