const train=[[1,4,0],[2,9,3],[3,2,7],[4,6,9],[5,11,1],[6,0,4],[7,7,10],[8,3,5],[9,10,8],[10,5,11],[11,8,2],[0,1,6]];
const y=[1,1,0,1,0,1,1,0,0,1,0,0];
const ev=[[4,7,2],[8,5,8],[3,3,10],[10,10,1]];
const perm=[[0,1,2],[0,2,1],[1,0,2],[1,2,0],[2,0,1],[2,1,0]];
function fit(x,z,pen){
 const avg=[0,1,2].map(j=>x.reduce((s,r)=>s+r[j],0)/x.length);
 const sd=avg.map((v,j)=>Math.sqrt(x.reduce((s,r)=>s+(r[j]-v)**2,0)/x.length));
 const scale=r=>r.map((v,j)=>(v-avg[j])/sd[j]);
 const a=x.map(scale), b=z.map(scale);
 const m=avg.map((_,j)=>[...avg.map((_,k)=>a.reduce((s,r)=>s+r[j]*r[k],Number(j===k)*pen[j])),a.reduce((s,r,i)=>s+r[j]*(y[i]-.5),0)]);
 for(let i=0;i<3;i++){
  const pivot=m[i][i]; for(let j=i;j<4;j++)m[i][j]/=pivot;
  for(let k=0;k<3;k++)if(k!==i){const c=m[k][i];for(let j=i;j<4;j++)m[k][j]-=c*m[i][j];}
 }
 return b.map(r=>.5+r.reduce((s,v,j)=>s+v*m[j][3],0));
}
const delta=(x,y)=>Math.max(...x.map((v,i)=>Math.abs(v-y[i])));
const iso=[1,1,1], ani=[1,4,16], ref=[fit(train,ev,iso),fit(train,ev,ani)];
let max=[0,0,0], altered=0;
for(const p of perm)for(let mask=0;mask<8;mask++){
 const f=x=>x.map(r=>p.map((j,i)=>r[j]*(((mask>>i)&1)?-1:1)));
 const vals=[delta(ref[0],fit(f(train),f(ev),iso)),delta(ref[1],fit(f(train),f(ev),ani)),delta(ref[1],fit(f(train),f(ev),p.map(j=>ani[j])))];
 max=max.map((v,i)=>Math.max(v,vals[i]));
 altered+=Number(vals[1]>1e-10);
}
const mix=x=>x.map(r=>[r[0]+r[1],r[1],r[2]]);
const rotate=x=>x.map((r,i)=>[x[(i+1)%x.length][0],r[1],r[2]]);
if(max[0]>1e-10||max[2]>1e-10)throw Error('equivariance');
console.log(JSON.stringify({max,altered,shear:delta(ref[0],fit(mix(train),mix(ev),iso)),rotate:delta(ref[0],fit(rotate(train),rotate(ev),iso))}));