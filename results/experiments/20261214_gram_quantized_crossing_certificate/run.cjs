const vals=[[-2,-1],[-1,0,1],[1,2]],rep=[-1,0,1],N=8,T=4;
const out={words:3**N,exact_rank:0,exact_sign_including_absent:0,exact_presence:0,certified_interval:0,wrong_certificates:0,missed_unique:0,midpoint_may_be_wrong:0,midpoint_definitely_wrong:0,midpoint_definitely_wrong_presence:0,example:null};
const sign=s=>s[0],present=s=>s!=='N';
for(let n=0;n<out.words;n++){
 let codes=Array.from({length:N},(_,i)=>Math.floor(n/3**i)%3);
 let alive=new Set([0]),ends=new Set(),lo=0,hi=0,earlySafe=true,cert=null,r=0,guess='N';
 for(let i=0;i<N;i++){
   const k=codes[i],w=vals[k],more=new Set();
   for(const a of alive)for(const e of w){const v=a+e;if(Math.abs(v)>=T)ends.add((v<0?'-':'+')+(i+1));else more.add(v);}
   alive=more;
   lo+=w[0];hi+=w[w.length-1];
   if(earlySafe&&(lo>=T||hi<=-T))cert=(lo>=T?'+':'-')+(i+1);
   earlySafe&&=lo>-T&&hi<T;
   if(guess==='N'){r+=rep[k];if(Math.abs(r)>=T)guess=(r<0?'-':'+')+(i+1);}
 }
 if(earlySafe)cert='N';
 if(alive.size)ends.add('N');
 out.exact_rank+=ends.size===1;
 out.exact_sign_including_absent+=new Set([...ends].map(sign)).size===1;
 out.exact_presence+=new Set([...ends].map(present)).size===1;
 if(cert!==null){out.certified_interval++;if(!ends.has(cert)||ends.size!==1)out.wrong_certificates++;}
 if(cert===null&&ends.size===1){out.missed_unique++;if(!out.example)out.example={codes,oracle:[...ends][0]};}
 if(ends.size!==1||!ends.has(guess))out.midpoint_may_be_wrong++;
 if(!ends.has(guess))out.midpoint_definitely_wrong++;
 if(![...ends].some(s=>present(s)===present(guess)))out.midpoint_definitely_wrong_presence++;
}
if(out.wrong_certificates)throw Error('false certainty');
console.log(JSON.stringify(out,null,2));
