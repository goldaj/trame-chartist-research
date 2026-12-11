const W=8, A=[-2,-1,1,2], INF=100;
function audit(){
 let n=0,exact=0,atMost=0,dominated=0,novel=0,witness=null,firstDifferent=0,ablateGuard=0;
 for(let id=0;id<4**W;id++){
   const w=Array.from({length:W},(_,i)=>A[(id>>2*i)&3]);let f0=0,f1=0,seen=false,any=0;
   for(let k=3;k<=W;k++){
     const c=[INF,INF,INF];
     for(let j=0;j<=2;j++)for(let m=0;m<2**(k-1);m++){
       let m1=m,count=0;while(m1){m1&=m1-1;count++}if(count!==j)continue;
       for(let z=0;z<2;z++){
         let q=z,t=0;for(let i=0;i<k;i++){if(i)q^=m>>(i-1)&1;if((w[i]>0)!==!!q)t+=Math.abs(w[i]);}
         c[j]=Math.min(c[j],t);
       }
     }
     const [a,b,d]=c;if(d>=a)continue;n++;
     const e=2*b>a+d, aa=2*Math.min(a,b)>a+d;
     exact+=+e;atMost+=+aa;dominated+=+(b>a);novel+=+(e&&b<a);
     if(e&&b<a)witness??={w:w.slice(0,k),c};
     if(seen&&e&&!f0)f0=k;if(seen&&aa&&!f1)f1=k;if(e&&!any)any=k;
     if(!e)seen=true;
   }
   firstDifferent+=+(f0!==f1);ablateGuard+=+(f0!==any);
 }
 return {gain_prefixes:n,exact_gap:exact,at_most_gap:atMost,strict_dominated:dominated,gap_despite_strict_improvement:novel,witness,firstDifferent,ablateGuard};
}
console.log(JSON.stringify(audit(),null,2));
