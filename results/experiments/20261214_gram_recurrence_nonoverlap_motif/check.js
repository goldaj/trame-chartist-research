function tokens(s){
 const K=3,R=2,out=[];
 let open=null,last=-1,matched=0;
 for(let t=0;t<s.length;t++){
  if(open){
   const ref=open.next[matched],good=s[t]===ref;
   matched+=1;
   if(!good||matched===R){
     out.push({start:open.start,signal:open.signal,at:t,ref:open.idx,type:good?'return':'fork'});
     last=t;open=null;matched=0;
   }
   continue;
  }
  const i=t-K+1;if(i<=last||i<K+R)continue;
  const key=s.slice(i,t+1);
  let j=i-K-R;
  while(j>=0&&s.slice(j,j+K)!==key)j--;
  if(j<0)continue;
  const next=s.slice(j+K,j+K+R);
  if(next.length!==R||j+K+R>i)throw Error('lookahead');
  open={start:i,signal:t,next,idx:j};
 }
 return out;
}
function raw(s){let out=[],last=-1;for(let t=2;t<s.length;t++){let i=t-2;if(i<=last)continue;const key=s.slice(i,t+1);for(let j=i-3;j>=0;j--)if(s.slice(j,j+3)===key){out.push(t);last=t;break;}}return out;}
const wire=JSON.stringify;let checks=0,st=0,na=0,tr=0,forks=0,witness=null;
for(let z=0;z<4096;z++){
 const s=z.toString(2).padStart(12,'0'),o=tokens(s);st+=+(o.length>0);const r=raw(s);na+=+(r.length>0);
 for(let i=0;i<13;i++){if(wire(tokens(s.slice(0,i)))!==wire(o.filter(x=>x.at<i)))throw Error('prefix');checks++;}
 if(wire(o)!==wire(tokens(s.replace(/[01]/g,v=>v==='0'?'1':'0'))))throw Error('symmetry');
 if(o.some((x,j)=>x.ref+5>x.start||x.at<=x.signal||(j>0&&x.start<=o[j-1].at)))throw Error('overlap');
 for(const x of o)if(x.type==='return')tr++;else forks++;
 if(!witness&&o.length&&o[0].at>r[0])witness={s,o,r};
}
console.log(JSON.stringify({checks,st,na,tr,forks,witness}));

