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
const N=8;let full=0,frag=0,deep=0,terminalDiff=0,tested=0,hist={},complexity={},witness=null;
for(let code=0;code<4**N;code++){
 const w=Array.from({length:N},(_,j)=>1+((code>>(2*j))&3));
 let first=0,firstAny=0,need=0;
 for(let n=4;n<=N;n++){
  const m=cut(w.slice(0,n))[0];tested++;
  if(firstAny===0&&m>0)firstAny=n;
  if(first===0&&m>=2){first=n;need=m;}
 }
 if(firstAny)full++;
 if(first){frag++;hist[first]=(hist[first]??0)+1;complexity[need]=(complexity[need]??0)+1;if(need>=3)deep++;}
 const later=cut([...w].reverse())[0];
 if(later!==cut(w)[0])throw Error('terminal symmetry');
 const x=cut([2,1,1,2]),y=cut([1,1,2,2]);if(x[0]!==1||y[0]!==2)throw Error('fixture');
 if(first&&firstAny!==first&&witness===null)witness={w,first,firstAny,need};
 terminalDiff+=first!==firstAny;
}
return {N,words:4**N,tested,full,frag,deep,hist,complexity,terminalDiff,witness};
}
console.log(JSON.stringify(run()));
