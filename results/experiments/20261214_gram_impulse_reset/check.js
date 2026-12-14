const letters=[-3,-2,-1,1,2,3], r=[];
function make(w){
 if(w.length!==4){for(const x of letters)make([...w,x]);return;}
 const p=w.filter(v=>v>0),n=w.filter(v=>v<0).map(Math.abs);
 if(p.length!==2)return;
 const cost=(a,b)=>a.reduce((s,v,j)=>s+Math.abs(v-b[j]),0);
 const d=cost(p,n),i=cost([...p].sort((a,b)=>a-b),[...n].sort((a,b)=>a-b));
 if(i>d)throw Error('assignment');
 r.push({w,d,i});
}
make([]);
const res={all:6**8,balancedFirstAndSecond:r.length**2,failedFirst:0,reset:0,mean:0,inventory:0,both:0,resetOnly:0,meanOnly:0,inventoryOnlyAfterFailure:0,oldExact:0};const witnesses={};
for(const a of r)for(const b of r){
 if(a.d<=1)continue;
 res.failedFirst++;
 const reset=b.d<=1,mean=a.d+b.d<=2,inventory=b.i<=1;
 res.reset+=+reset;res.mean+=+mean;res.inventory+=+inventory;
 res.both+=+(reset&&mean);res.resetOnly+=+(reset&&!mean);res.meanOnly+=+(mean&&!reset);
 res.inventoryOnlyAfterFailure+=+(inventory&&!reset);
 res.oldExact+=+(a.d+b.d<=1);
 if(reset&&!mean)witnesses.resetOnly??={a,b};
 if(reset&&mean)witnesses.both??={a,b};
 if(inventory&&!reset)witnesses.inventoryOnly??={a,b};
 if(mean&&!(a.d===2&&b.d===0))throw Error('dilution identity');
}
if(res.meanOnly||res.oldExact||res.both!==res.mean)throw Error('inclusion');
console.log(JSON.stringify({res,witnesses},null,2));