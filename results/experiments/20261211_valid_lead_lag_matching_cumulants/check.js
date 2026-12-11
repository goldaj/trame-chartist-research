const W=8;
function route(w,mode='main'){
 let p=[],v=[],last=0;
 for(let i=0;i<w.length;i++){
  const t=i+1;if(w[i]&1)p.push(i);if(w[i]&2)v.push(i);
  if(p.length!==v.length||p.length<1)continue;
  const d=p.map((q,j)=>q-v[j]),lim=mode==='wide'?2:1,lead=d.every(x=>x>=0&&x<=lim),lag=d.every(x=>x<=0&&x>=-lim);
  const unequal=d.some(q=>q!==0);
  if(t>=3&&(mode==='no_guard'||last)&&(mode==='unbounded'?unequal:lead!==lag)){
   return [t,lead===lag?0:lead?1:-1,d.filter(x=>x!==0).length,last?t-last:0];
  }
  if(lead&&lag)last=t;
 }
 return [0,0,0,0];
}
function cumulative(w,mode='main'){
 let p=0,v=0,all=true,lag=true,last=0;
 const pp=[0],vv=[0],max=mode==='wide'?2:1;
 for(let i=0;i<w.length;i++){
  const t=i+1;p+=w[i]&1;v+=(w[i]>>1)&1;
  all&&=v>=p&&p>=vv[Math.max(0,t-max)];
  lag&&=p>=v&&v>=pp[Math.max(0,t-max)];
  pp.push(p);vv.push(v);
  if(p&&p===v){
   if(t>=3&&(mode==='no_guard'||last)&&all!==lag)return [t,all?1:-1,last];
   if(all&&lag)last=t;
  }
 }
 return [0,0,0];
}
function run(){
 let words=0,tries=0,closed=0,both=0,locCountAlias=0,countMismatch=0;
 for(let id=0;id<4**W;id++){
  const w=Array.from({length:W},(_,i)=>(id>>2*i)&3);words++;
  for(const mode of ['main','no_guard','wide']){
   const a=route(w,mode),b=cumulative(w,mode);tries++;
   if(a[0]!==b[0]||a[1]!==b[1]||(a[0]>0&&a[3]!== (b[2]?a[0]-b[2]:0)))throw Error('mismatch '+id+mode);
   if(mode==='main'&&a[0]){
    closed++;const pre=w.slice(0,a[0]);const aOnly=pre.filter(x=>x===1).length,bOnly=pre.filter(x=>x===2).length;
    locCountAlias+=+(a[2]===aOnly);countMismatch+=+(aOnly!==bOnly);
    both+=+(route(w,'unbounded')[0]===a[0]||route(w,'no_guard')[0]===a[0]||route(w,'wide')[0]===a[0]);
   }
  }
 }
 if(countMismatch)throw Error('balance');
 return {words,tries,closed,both,locCountAlias};
}
console.log(JSON.stringify(run(),null,2));
