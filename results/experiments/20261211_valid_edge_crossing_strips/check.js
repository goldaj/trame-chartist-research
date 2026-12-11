function run(){
 const step=[[1,1],[1,-1],[-1,2],[-1,-2]];
 const det=(a,b,c)=>(b.x-a.x)*(c.y-a.y)-(b.y-a.y)*(c.x-a.x);
 const orient=(a,b)=>a.x<b.x?[a.x,a.y,b.y]:[b.x,b.y,a.y];
 let checked=0,crossed=0,newFirst=0,withRepeat=0,coincident=0,contact=0,postLoss=0;
 for(let z=0;z<4**8;z++){
  const p={x:0,y:0},path=[p];let first=0,repeat=0;
  for(let i=0;i<8;i++){
   const a=path.at(-1),v=step[z>>(2*i)&3],b={x:a.x+v[0],y:a.y+v[1]};
   if(!repeat&&path.some(t=>t.x===b.x&&t.y===b.y))repeat=i+1;
   let m=0;
   for(let j=0;j<i-1;j++){
    const c=path[j],d=path[j+1],u=orient(a,b),v=orient(c,d);
    const x=(u[0]===v[0])&&(u[1]-v[1])*(u[2]-v[2])<0;
    const y=det(a,b,c)*det(a,b,d)<0&&det(c,d,a)*det(c,d,b)<0;
    if(x!==y)throw Error('strip mismatch');
    checked++;crossed+=x;m+=x;
    if(u[0]===v[0]&&(u[1]===v[1]||u[2]===v[2])){
      if(u[1]===v[1]&&u[2]===v[2])coincident++;else contact++;
    }
   }
   if(!first&&m)first=i+1;
   path.push(b);
  }
  if(first){if(!repeat||first<repeat)newFirst++;else if(first===repeat)withRepeat++;else postLoss++;}
 }
 return {checked,crossed,newFirst,withRepeat,postLoss,coincident,contact};
}
console.log(JSON.stringify(run()));
