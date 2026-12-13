const A=x=>{if(!x)throw Error("fixture");};
function parse(x,y) {
 let l=[0,0],h=[4,4];
 for(let i=0;i<x.length;i++){
  for(const [j,z] of [[0,x[i]],[1,y[i]]]){
   const r=z>>1,k=z&1;
   if(k)h[j]=Math.min(h[j],r);else l[j]=Math.max(l[j],r+1);
  }
  if(l.some((v,j)=>v>h[j]))return -(i+1);
  if(Math.max(...l)>Math.min(...h))return i+1;
 }
 return 0;
}
function oracle(x,y) {
 for(let i=1;i<=x.length;i++){
  const S=[x,y].map(v=>Array.from({length:5},(_,k)=>k)
    .filter(k=>v.slice(0,i).every(z=>Number((z>>1)>=k)===(z&1))));
  if(S.some(v=>!v.length))return -i;
  if(!S[0].some(k=>S[1].includes(k)))return i;
 }
 return 0;
}

function clash(a,b){return (a&1)===0&&(b&1)===1&&(a>>1)>=(b>>1);}
function pairs(x,y,n){
 let inside=false;
 const cross=[];
 for(let i=0;i<n;i++)for(let j=0;j<n;j++){
  inside ||= clash(x[i],x[j])||clash(y[i],y[j]);
  if(clash(x[i],y[j])||clash(y[i],x[j]))cross.push([i,j]);
 }
 return {inside,cross};
}
const m={paths:64**3,fracture:0,same_at_close:0,any_cross_time:0,only_cross_time:0,must_look_two_back:0,late:0,late_persists_last_two:0,late_last_two_conflict:0,late_last_two_unclosed:0,by_step:{}};
for(let w=0;w<m.paths;w++){
 const x=[w&7,(w>>6)&7,(w>>12)&7],y=[(w>>3)&7,(w>>9)&7,(w>>15)&7];
 const z=parse(x,y);let q=0,L;
 for(let n=1;n<=3;n++){L=pairs(x,y,n);if(L.inside){q=-n;break;}else if(L.cross.length){q=n;break;}}
 A(q===z);
 if(z<=0)continue;
 m.fracture++;
 const f=z-1;
 A(L.cross.every(([i,j])=>Math.max(i,j)===f));
 const same=L.cross.some(([i,j])=>i===j);
 const cross=L.cross.some(([i,j])=>i!==j);
 m.same_at_close+=Number(same);m.any_cross_time+=Number(cross);m.only_cross_time+=Number(!same);
 m.must_look_two_back+=Number(L.cross.every(([i,j])=>Math.abs(i-j)>1));
 if(z>1){
  m.late++;
  const r=parse(x.slice(z-2,z),y.slice(z-2,z));
  m.late_persists_last_two+=Number(r>0);
  m.late_last_two_conflict+=Number(r<0);
  m.late_last_two_unclosed+=Number(r===0);
 }
 const c=m.by_step[z]??=[0,0,0];
 c[0]++; c[1]+=Number(!same);c[2]+=Number(cross);
}
console.log(JSON.stringify(m,null,2));