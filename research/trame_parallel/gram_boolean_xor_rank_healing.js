function pop(x){let n=0;for(;x;x&=x-1)n++;return n;}
function bool(S){
 if(!S)return 0;
 let b=3;
 for(let a=1;a<8;a++){
  if((S&~(1<<(a-1)))===0)return 1;
  for(let c=a+1;c<8;c++)if((S&~((1<<(a-1))|(1<<(c-1))|(1<<((a|c)-1))))===0)b=2;
 }
 return b;
}
function xor(S){
 const span=[0];let rank=0;
 for(let a=1;a<8;a++)if((S&(1<<(a-1)))&&!span.includes(a)){
  span.push(...span.map(v=>v^a));rank++;
 }
 return rank;
}
function brute(S){
 let best=3;
 for(let g=0;g<128;g++){
  if(pop(g)>=best)continue;
  const a=[0];
  for(let j=1;j<8;j++)if(g&(1<<(j-1)))a.push(...a.map(v=>v|j));
  if(Array.from({length:7},(_,i)=>i+1).every(j=>!(S&(1<<(j-1)))||a.includes(j)))best=pop(g);
 }
 return best;
}
function audit(){
 let n=8**6, out={n,divergentSets:0,divergentTripleSets:0,closures:0,healed:0,fourth:0,gaps:{},example:{}};
 for(let s=0;s<128;s++){
  const a=bool(s),b=xor(s);
  if(a!==b){out.divergentSets++;if(pop(s)===3)out.divergentTripleSets++;else throw Error('three required');}
 }
 for(let w=0;w<n;w++){
  let s=0,start=0;const z=Array.from({length:6},(_,k)=>(w>>(3*k))&7);
  for(let i=0;i<6;i++){
   const j=z[i];if(j)s|=1<<(j-1);
   const p=pop(s), b=bool(s),x=xor(s);
   if(p===4){out.fourth++;if(start) {
     if(b!==3||x!==3)throw Error('healing');
     out.healed++;out.gaps[i+1-start]=(out.gaps[i+1-start]||0)+1;
     out.example.healed??={z,start,end:i+1};
   } else {out.example.simpleOnly??={z,end:i+1};}break;}
   if(!start&&b!==x){start=i+1;out.closures++;}
  }
 }
 return out;
}
if(typeof process!=="undefined")console.log(JSON.stringify(audit(),null,2));
