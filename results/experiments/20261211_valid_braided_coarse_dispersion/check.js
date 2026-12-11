function run(){
function axes(w){
 const c=[w[0]+w[1],w[2]+w[3],w[4]+w[5]], t=[w[0]+w[3],w[1]+w[4],w[2]+w[5]];
 const d=Math.max(...c)-Math.max(...t), e=Math.min(...c)-Math.min(...t);
 return {c,t,d,e,kind:d*e>0?2:(d===0&&e===0?0:1)};
}

let checked=0,incomparable=0,eqDispIncomp=0,strictComparable=0,varianceTied=0,varianceSigns={},bider=[];let currentDiff=0;
const sq=a=>a.reduce((s,x)=>s+x*x,0);
for(let z=0;z<4**6;z++){
 const w=Array.from({length:6},(_,j)=>1+((z>>(j*2))&3)),x=axes(w);
 const a=[...x.c].sort((a,b)=>b-a),b=[...x.t].sort((a,b)=>b-a);
 let d=0,u=false,v=false;
 for(let i=0;i<3;i++){d+=a[i]-b[i];u||=d>0;v||=d<0;}
 const state=u&&v?2:u||v?1:0;
 if(state!==x.kind||d!==0)throw Error('cumulative comb');
 checked++;const delta=sq(a)-sq(b);varianceTied+=delta===0;
 if(state===2){incomparable++;eqDispIncomp+=delta===0;const k=String(Math.sign(delta));varianceSigns[k]=(varianceSigns[k]??0)+1;}
 if(state===1)strictComparable++;
}
const hist={};let both=0,closure=0,checks=0;
for(let z=0;z<4**8;z++){
 const w=Array.from({length:8},(_,j)=>1+((z>>(j*2))&3));
 let first=0,pre=axes(w.slice(0,6));
 for(let k=7;k<=8;k++){
  const cur=axes(w.slice(k-6,k));checks++;
  if(!first&&pre.kind===1&&cur.kind===2){
   first=k;closure++;const delta=sq(cur.c)-sq(cur.t),key=String(Math.sign(delta));hist[key]=(hist[key]??0)+1;
  }
  pre=cur;
 }
}
return {checked,incomparable,eqDispIncomp,strictComparable,varianceTied,varianceSigns,checks,closure,closureDispersionSign:hist};
}
console.log(JSON.stringify(run()));
