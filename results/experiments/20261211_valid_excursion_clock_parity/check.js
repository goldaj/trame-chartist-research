const W=8;
function route(w){
 let a=0,b=0,a0=0,b0=0,a1=0,b1=0,sa=0,sb=0,n=0,full=0,oneLead=0,oneEnd=0;
 for(let i=0;i<w.length;i++){
   const k=i+1,x=w[i];a+=x>=2?1:-1;b+=(x&1)?1:-1;
   if(!a0&&Math.abs(a)>=2)a0=k;
   if(!b0&&Math.abs(b)>=2)b0=k;
   if(!a1&&Math.abs(a)>=3){a1=k;sa=Math.sign(a);}
   if(!b1&&Math.abs(b)>=3){b1=k;sb=Math.sign(b);}
   if(a0&&b0&&a0!==b0&&!oneLead)oneLead=k;
   if(!oneEnd&&(a1||b1))oneEnd=k;
   if(a1&&b1&&!full){full=k;if((a0-b0)*(a1-b1)<0)n=k;}
 }
 return {n,a0,b0,a1,b1,sa,sb,full,oneLead,oneEnd};
}
function audit(){
 let dif=0,npre=0,parity=0,candidate=0,extension=0,pairs={},signs={};
 for(let id=0;id<4**W;id++){
   const w=Array.from({length:W},(_,i)=>(id>>2*i)&3);let q=route(w);
   const p=q.a0===2&&q.a1===7&&q.b0===4&&q.b1===5||q.b0===2&&q.b1===7&&q.a0===4&&q.a1===5;
   dif+=+(p!==(q.n>0));candidate+=+p;
   if(p){pairs[[q.a0,q.b0,q.a1,q.b1]]=(pairs[[q.a0,q.b0,q.a1,q.b1]]||0)+1;
     signs[[q.sa,q.sb]]=(signs[[q.sa,q.sb]]||0)+1;}
   parity+=+([q.a0,q.b0].some(x=>x%2===1)||[q.a1,q.b1].some(x=>x>0&&x%2===0));
   for(let j=0;j<4;j++){let v=route(w.concat(j));extension+=+(v.n===9);npre++;}
 }
 return {dif,npre,parity,candidate,extension,pairs,signs};
}
console.log(JSON.stringify(audit(),null,2));
