function experiment(){
const words=(n)=>n===0?[[]]:words(n-1).flatMap(w=>Array.from({length:8},(_,q)=>[...w,[q>>1,(q>>1)+(q&1)]]));
const out={windows:0,windowsWithRedundancy:0,edges:[0,0],covers:[0,0],certificatePairs:0,mixedUnrelated:0};
for(const W of words(5)){
 out.windows++;const n=W.length;let red=false;
 for(let d=0;d<2;d++){
 const E=(i,j)=>i<j&&(d===0?W[i][1]<W[j][0]:W[j][1]<W[i][0]);
 const C=(i,j)=>E(i,j)&&!W.some((_,k)=>E(i,k)&&E(k,j));
 const reach=(i,j)=>C(i,j)||W.some((_,k)=>i<k&&k<j&&C(i,k)&&reach(k,j));
 for(let i=0;i<n;i++)for(let j=i+1;j<n;j++){
 if(E(i,j)!==reach(i,j))throw Error("cover closure");
 if(E(i,j)){out.edges[d]++;if(C(i,j))out.covers[d]++;else red=true;}
 out.certificatePairs++;
 }
 }
 out.windowsWithRedundancy+=+red;
 if(W[0][1]<W[1][0]&&W[2][1]<W[1][0]&&!(W[0][1]<W[2][0]||W[2][1]<W[0][0]))out.mixedUnrelated++;
}
out.example=[[0,1],[3,4],[0,1]];
return out;
}
console.log(JSON.stringify(experiment(), null, 2));
