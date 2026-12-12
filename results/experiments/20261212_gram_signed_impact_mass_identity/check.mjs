let m=[0,0,0,0,0,0];
for(let z=0;z<729;z++){
  let r=Array.from({length:6},(_,i)=>Math.floor(z/3**i)%3-1);
  let a=r.reduce((x,k)=>x+Math.abs(k),0);
  if(!a)continue;
  let idx=r.map((x,i)=>x?i:-1).filter(i=>i>=0);
  for(let n=1;n<64;n++){
    let v=r.map((_,i)=>(n>>i)&1);
    let w=v.reduce((x,b)=>x+b,0);
    function E(u){
      let p=0,k=0,f=0;
      r.forEach((s,i)=>{if(s>0)p+=w-u[i]*a;else if(s<0)k+=w-u[i]*a;else f+=u[i]});
      if(p+k!==f*a)throw Error('partition');
      return [p,k,f];
    }
    let b=E(v),s=E([v[5],...v.slice(0,5)]),u=v.slice();
    idx.forEach((k,i)=>u[k]=v[idx[(i+idx.length-1)%idx.length]]);
    let j=E(u);
    if(j[2]!==b[2])throw Error('mass at zero');
    m[0]++;
    m[1]+=(b[0]===-b[1]);
    m[2]+=(b[2]!==s[2]);
    m[3]+=(b[0]!==s[0]||b[1]!==s[1]);
    m[4]+=(b[0]!==j[0]||b[1]!==j[1]);
    m[5]+=(b[0]!==s[0]||b[1]!==s[1])&&(b[2]===s[2]);
  }
}
console.log(m);
