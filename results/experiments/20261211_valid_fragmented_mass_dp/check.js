function run(){
function cut(w){
 const W=w.reduce((a,b)=>a+b,0);
 if(W&1)return [0,0,0];const half=W/2;
 let sum=0,local=0;
 for(let j=0;j<w.length-1;j++){sum+=w[j];if(sum===half)local=j+1;}
 let min=99,multiplicity=0;
 // Fix first position in pocket 1: the other assignment is its complement.
 for(let mask=1;mask<(1<<w.length);mask+=2){
  let a=0,changes=0,prev=1;
  for(let j=0;j<w.length;j++){
   const bit=(mask>>j)&1;
   if(bit)a+=w[j];if(bit!==prev)changes++;prev=bit;
  }
  if(a===half){
   if(changes<min){min=changes;multiplicity=0;}
   if(changes===min)multiplicity++;
  }
 }
 if(min===99)return [0,0,0];
 if((min===1)!==(local>0))throw Error('contiguous equivalence');
 return [min,local,multiplicity];
}

function next(old,weight){
 const nm=new Map();
 for(const [key,[cost,multiplicity]] of old){
  const sum=key>>1,side=key&1;
  for(let t=0;t<2;t++){
   const k=((sum+t*weight)<<1)|t,m=cost+(side!==t),r=nm.get(k);
   if(!r||m<r[0])nm.set(k,[m,multiplicity]);
   else if(m===r[0])r[1]+=multiplicity;
  }
 }
 return nm;
}
function values(w){
 let old=new Map([[w[0]*2+1,[0,1]]]), total=w[0], ans=[];
 for(let i=1;i<w.length;i++){
  const x=w[i];total+=x;old=next(old,x);
  if(i<3)continue;
  if(total&1){ans.push([0,0]);continue;}
  const a=old.get(total)??[99,0],b=old.get(total+1)??[99,0], cost=Math.min(a[0],b[0]);
  ans.push(cost===99?[0,0]:[cost,(a[0]===cost?a[1]:0)+(b[0]===cost?b[1]:0)]);
 }
 return ans;
}
let checked=0,sortDisagreements=0,sortClosureLost=0,sortClosureGained=0,sortedClosures=0;
function first(a){return a.findIndex(x=>x[0]>=2);}
for(let u=0;u<4**8;u++){
 const w=Array.from({length:8},(_,i)=>1+((u>>(i*2))&3));
 const a=values(w);
 for(let i=0;i<5;i++){
  const x=cut(w.slice(0,i+4));if(a[i][0]!==x[0]||a[i][1]!==x[2])throw Error('enumeration');
  checked++;
 }
 const b=values([...w].sort((a,b)=>a-b));
 const i=first(a),j=first(b);
 sortDisagreements+=i!==j;sortedClosures+=j>=0;
 sortClosureLost+=i>=0&&j<0;sortClosureGained+=j>=0&&i<0;
}
return {checked,words:4**8,sortDisagreements,sortClosureLost,sortClosureGained,sortedClosures};
}
console.log(JSON.stringify(run()));
