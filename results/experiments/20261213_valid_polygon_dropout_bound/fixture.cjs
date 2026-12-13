// node fixture.cjs (no dependencies).
const assert=require("node:assert/strict");
const d=[[1,0],[0,1],[-1,0],[0,-1]],det=([a,b],[c,e])=>a*e-b*c;
const tri=(a,b,c)=>det(d[a],d[b])+det(d[a],d[c])+det(d[b],d[c]);
const cross=p=>p.slice(1).reduce((s,z,i)=>s+det(p[i],z),0);
const enough=(w,A)=>A!==0&&w.slice(2).every((c,j)=>Math.sign(A-tri(w[j],w[j+1],c))===Math.sign(A));
let triMax=0;for(let i=0;i<4;i++)for(let j=0;j<4;j++)for(let k=0;k<4;k++)triMax=Math.max(triMax,Math.abs(tri(i,j,k)));
assert.equal(triMax,2);
const sizes={};let sample=null,rotationSample=null;
for(const n of [4,6,8,10]){
 const s={closed:0,area_two:0,area_two_robust:0,area_two_fragile:0,larger:0,larger_fragile:0,different_robustness_by_rotation:0,direct_checks:0};
 function rec(w,x,y,p){
   if(Math.abs(x)+Math.abs(y)>n-w.length)return;
   if(w.length<n){for(let j=0;j<4;j++){const [a,b]=d[j];rec([...w,j],x+a,y+b,[...p,[x+a,y+b]]);}return;}
   assert.equal(x,0);assert.equal(y,0);s.closed++;
   const A=cross(p);
   if(!A)return;
   const safe=enough(w,A);
   for(let j=0;j<n-2;j++){
    const direct=cross(p.slice(0,j+1).concat(p.slice(j+3)));
    assert.equal(direct,A-tri(w[j],w[j+1],w[j+2]));s.direct_checks++;
   }
   if(Math.abs(A)===2){
    s.area_two++;if(safe){s.area_two_robust++;sample??={w,A};}else s.area_two_fragile++;
   }else if(Math.abs(A)>2){s.larger++;s.larger_fragile+=+!safe;}
   if(w.some((_,k)=>enough(w.slice(k).concat(w.slice(0,k)),A)!==safe)){
    s.different_robustness_by_rotation++;rotationSample??={w,A,safe,rotations:w.map((_,k)=>enough(w.slice(k).concat(w.slice(0,k)),A))};
   }
 }
 rec([],0,0,[[0,0]]);sizes[n]=s;
}
console.log(JSON.stringify({triMax,sizes,sample,rotationSample},null,2));