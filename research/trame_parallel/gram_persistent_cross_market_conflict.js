// Confirmation of an oriented disagreement without bridging a missing close.
const conflict=(a,b)=>a===-b?a:0;
function close(word,mode){
 let old=0;for(let i=0;i<word.length;i++){
  const q=word[i]??0;
  if(q!==0&&(mode==="single"||old!==0&&(mode==="both"||old===q)))return {at:i+1,type:q};
  old=q;
 }
 return null;
}
const a={single:0,both:0,oriented:0},at={};
for(let m=0;m<256;m++){
 const s=m.toString(4).padStart(4,"0").split("").map(Number);
 const z=s.map(k=>conflict(k&2?1:-1,k&1?1:-1));
 for(const k of Object.keys(a)){
  const out=close(z,k);a[k]+=+!!out;
  if(k==="oriented"&&out){at[out.at]=(at[out.at]||0)+1;
   if(close(z.slice(0,out.at),k).at!==out.at)throw Error("extension");
  }
 }
}
if(close([1,null,1],"oriented")||close([1,-1,1,-1],"oriented")||close([1,1],"oriented").at!==2)throw Error("guard");
console.log(JSON.stringify({n:256,closed:a,time_oriented:at},null,2));
