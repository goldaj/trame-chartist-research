// Fast leak sign equals current impulse sign plus a one-step idle carry.
function audit(){
 let n=0,steps=0,max=0,firstCarry=0;
 for(let k=1;k<=10;k++)for(let j=0;j<3**k;j++){
  const w=j.toString(3).padStart(k,'0').split('').map(v=>+v-1);let b=0;
  n++;
  for(let i=0;i<k;i++){
   const x=w[i];b=Math.trunc(b/4)+8*x;steps++;max=Math.max(max,Math.abs(b));
   const y=x||w[i-1]||0;
   if(Math.sign(b)!==y)throw Error('sign alias');
   if(x===0&&y!==0)firstCarry++;
  }
 }
 return {n,steps,max,firstCarry};
}
if(typeof process!=="undefined")console.log(JSON.stringify(audit(),null,2));
