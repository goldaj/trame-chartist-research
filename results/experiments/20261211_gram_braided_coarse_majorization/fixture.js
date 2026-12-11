function run(){
function axes(w){
 const c=[w[0]+w[1],w[2]+w[3],w[4]+w[5]], t=[w[0]+w[3],w[1]+w[4],w[2]+w[5]];
 const d=Math.max(...c)-Math.max(...t), e=Math.min(...c)-Math.min(...t);
 return {c,t,d,e,kind:d*e>0?2:(d===0&&e===0?0:1)};
}
let n=0,unguarded=0,check=0,reverse=0,witness=null,byPrefix={};
for(let i=0;i<4**8;i++){
 const w=Array.from({length:8},(_,j)=>1+((i>>(j*2))&3));
 let k=0,ku=0;
 for(let f=0;f<2;f++){
  const z=w.slice(f,f+6), old=axes(z),cur=axes(w.slice(f+1,f+7));
  const inverted=axes([...z].reverse());
  if(old.d!==inverted.d||old.e!==inverted.e)throw Error('reversal');
  check++;
  if(!ku&&cur.kind===2)ku=f+7;
  if(!k&&cur.kind===2&&old.kind===1){
   k=f+7;
   if(witness===null)witness={w:w.slice(0,k),old,cur};
  }
 }
 if(k){n++;byPrefix[k]=(byPrefix[k]??0)+1;}
 if(ku)unguarded++;
}
return {words:4**8,n,unguarded,check,byPrefix,witness};
}
console.log(JSON.stringify(run()));
