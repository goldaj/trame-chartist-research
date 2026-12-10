// Reborn three-candle intersection must genuinely move instead of revisiting its old band.
const widths=[[0,0],[0,1],[0,2],[1,1],[1,2],[2,2]];
function cut(seq){
 let last=null,sawHole=false,loose=0,strict=0;
 for(let i=2;i<seq.length;i++){
  const left=Math.max(seq[i][0],seq[i-1][0],seq[i-2][0]);
  const right=Math.min(seq[i][1],seq[i-1][1],seq[i-2][1]);
  if(left>right){sawHole=sawHole||!!last;continue;}
  if(sawHole&&last){
   if(!loose)loose=i+1;
   if(!strict&&(left>last[1]||right<last[0]))strict=i+1;
  }
  last=[left,right];sawHole=false;
 }
 return [strict,loose];
}
function audit(){
 let n=0,loose=0,strict=0,miss=0,delay=0,first=null,sameCenters=null,skipped=null;
 for(let k=3;k<=7;k++){
  const groups=new Map();
  for(let j=0;j<6**k;j++){
   let x=j;const w=[];for(let i=0;i<k;i++){w.push(widths[x%6]);x=Math.floor(x/6);}
   const z=cut(w);n++;loose+=!!z[1];strict+=!!z[0];miss+=!z[0]&&!!z[1];delay+=z[0]>z[1]&&!!z[1];
   if(k<=5)for(let l=1;l<=k;l++)if(cut(w.slice(0,l)).some((v,i)=>v!==(z[i]<=l?z[i]:0)))throw Error('suffix dependency');
   if(z[0]&&!first)first={w,z};
   if(!z[0]&&z[1]&&!skipped)skipped={w,z};
   const g=w.map(([a,b])=>a+b).join(',');const old=groups.get(g);
   if(old&&old.z[0]!==z[0]&&!sameCenters)sameCenters={a:old,b:{w,z}};
   if(!old)groups.set(g,{w,z});
  }
 }
 if(!first||!sameCenters||!skipped||first.z[0]!==5)throw Error('missing separation');
 return {n,loose,strict,miss,delay,first,sameCenters,skipped};
}
if(typeof process!=="undefined")console.log(JSON.stringify(audit(),null,2));
