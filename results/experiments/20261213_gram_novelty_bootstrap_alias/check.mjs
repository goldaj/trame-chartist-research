function parse(a,mode){
 const seen=new Set(mode==='primed'&&a.length>=2?[2*a[0]+a[1]]:[]);
 const closes=[];let i=0,k=2, ext=0, later=0;
 while(i+k<=a.length){
   const b=i+k, p=2*a[b-2]+a[b-1], fresh=!seen.has(p);
   closes.push(b);seen.add(p);
   const longer=(mode==='first-only'?i===0:fresh);
   if(longer){ext++;if(i>0)later++;}
   i=b;k=longer?4:2;
 }
 return {closes,k,age:a.length-i,ext,later};
}
let n=0,same=0,late=0,lateActuallyClosed=0;
const ss=Object.fromEntries(['empty','primed','first-only'].map(k=>[k,{open:0,late:0,mean:0}]));
for(let i=0;i<65536;i++){
 const a=Array.from({length:16},(_,j)=>(i>>j)&1);
 const x=parse(a,'empty'), y=parse(a,'primed'), z=parse(a,'first-only');n++;
 same+=Number(x.closes.join(',')===z.closes.join(','));
 late+=Number(x.later>0);
 lateActuallyClosed+=Number(x.closes.filter((b,j)=>j>1&&b-x.closes[j-1]===4).length>0);
 for(const [k,v] of [['empty',x],['primed',y],['first-only',z]]){
   ss[k].open+=Number(v.age>0);ss[k].late+=v.later;ss[k].mean+=v.closes.length;
   for(const width of [0,2,7,9,13,16]){
     const p=parse(a.slice(0,width),k).closes;
     const c=v.closes.filter(t=>t<=width);
     if(p.join()!==c.join())throw Error('causality');
   }
 }
}
console.log(JSON.stringify({n,same,late,lateActuallyClosed,ss}));