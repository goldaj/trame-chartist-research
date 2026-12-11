function run(){
function test(w){
 let best=0,all=0,last=0,first=0,seen=0,witness=null,firstEndpoint=0;
 const ends=[];
 for(let i=0;i<w.length;i++){
  let h=1,mask=1<<i,clen=0;
  for(let j=0;j<i;j++)if(w[j]<w[i]){
   const [len,common]=ends[j];
   if(len+1>h){h=len+1;mask=common|(1<<i);clen=1;}
   else if(len+1===h){mask&=common|(1<<i);clen++;}
  }
  ends.push([h,mask]);
  if(h>best){best=h;all=mask;last=1<<i;}
  else if(h===best){
   if(best>=2&&last&&(last&(last-1))===0&&!firstEndpoint)firstEndpoint=i+1;
   const old=all;all&=mask;last|=1<<i;
   if(best>=2&&old&&!all&&!first){first=i+1;witness={length:best,oldMask:old,latestMask:mask};}
  }
 }
 return {first,firstEndpoint,witness};
}

function lis(w,n,skip){
 let tails=[];
 for(let i=0;i<n;i++)if(i!==skip){
  const v=w[i];let p=0;while(p<tails.length&&tails[p]<v)p++;
  tails[p]=v;
 }
 return tails.length;
}
let checked=0,closes=0,pureNew=0,oldAnchors={};
for(let u=0;u<4**8;u++){
 const w=Array.from({length:8},(_,j)=>(u>>(j*2))&3),a=test(w);
 let k=0,ol=0,om=0;
 for(let n=1;n<=8;n++){
  checked++;
  const l=lis(w,n,-1);let m=0;
  for(let i=0;i<n;i++)if(lis(w,n,i)<l)m|=1<<i;
  if(ol===l&&l>=2&&om&&!m&&!k){
   k=n;closes++;
   const cnt=om.toString(2).split('1').length-1;
   oldAnchors[cnt]=(oldAnchors[cnt]??0)+1;
  }
  ol=l;om=m;
 }
 if(k!==a.first)throw Error('anchor mismatch');
 pureNew+=k>0&&k!==a.firstEndpoint;
}
return {checked,closes,pureNew,oldAnchors};
}
console.log(JSON.stringify(run()));
