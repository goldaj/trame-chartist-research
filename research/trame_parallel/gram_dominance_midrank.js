/* Exact tie bounds for cross-sign dominance. */
function audit(){
  let out={words:0,prefixes:0,closures:0,certified:0,oddAtZero:0,oddAtZeroUntied:0,example:null};
  const W=7,B=7;
  for(let code=0;code<B**W;code++){
    let u=code,first=0,r=0,T=0,imb=false;
    const P=[0,0,0,0],N=[0,0,0,0];
    out.words++;
    for(let k=1;k<=W;k++){
      const x=u%B-3;u=Math.floor(u/B);
      const v=Math.abs(x);
      if(x>0)for(let j=1;j<=3;j++)r+=Math.sign(v-j)*N[j];
      if(x<0)for(let j=1;j<=3;j++)r+=Math.sign(j-v)*P[j];
      if(x>0){T+=N[v];P[v]++;}
      if(x<0){T+=P[v];N[v]++;}
      let a=0,b=0,t=0,R=0,lo=0,hi=0;
      for(let j=1;j<=3;j++){
        const same=P[j]*N[j],before=a+b;
        R+=P[j]*(2*before+P[j]+N[j]+1);
        t+=same;
        lo+=P[j]*b-N[j]*a-same;
        hi+=P[j]*b-N[j]*a+same;
        a+=P[j];b+=N[j];
      }
      out.prefixes++;
      if(R-a*(a+b+1)!==r||r-T!==lo||r+T!==hi||T!==t)throw Error('identity');
      if(r===0&&a*b%2){out.oddAtZero++;if(T===0)out.oddAtZeroUntied++;}
      if(!first&&x&&k>=4&&imb&&r===0){
        first=k;out.closures++;
        if(T===0)out.certified++;
        else if(out.example===null){
          let m=code;const prefix=[];for(let j=0;j<k;j++){prefix.push(m%B-3);m=Math.floor(m/B);}
          out.example={prefix,crossTies:T,lower:lo,upper:hi};
        }
      }
      if(r!==0)imb=true;
    }
  }
  if(out.oddAtZeroUntied!==0)throw Error('parity');
  return out;
}
if(typeof process!=="undefined")console.log(JSON.stringify(audit(),null,2));
