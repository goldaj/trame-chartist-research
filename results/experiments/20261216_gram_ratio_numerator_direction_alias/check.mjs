const pts=[];
for(let d=1;d<=20;d++)for(let n=-d;n<=d;n++)pts.push([n,d]);
const first=new Map(),second=new Map();
let rev=0,alias=0,zeroRatioNonzeroNumerator=0,staleDisagree=0;
function add(m,key,v){const a=m.get(key)??[0,0];a[0]++;a[1]|=1<<(v+1);m.set(key,a);}
for(const [a,d] of pts)for(const [b,e] of pts){
 const n=Math.sign(b-a),r=Math.sign(b*d-a*e),h=Math.sign(e-d);
 if(Math.sign((b*1000)*(d*1000)-(a*1000)*(e*1000))!==r)throw Error("unit");
 const stale=Math.sign(b*d-a*d);
 if(stale!==n)throw Error("stale fixture");
 if(stale!==r)staleDisagree++;
 if(n!==r)alias++;
 if(n*r<0)rev++;
 if(r===0&&n!==0)zeroRatioNonzeroNumerator++;
 add(first,r,n);add(second,[r,h].join(","),n);
}
const stat=m=>[...m.values()].filter(([,bits])=>!(bits&(bits-1))).reduce((s,[x])=>s+x,0);
const out={n:pts.length**2,firstCertified:stat(first),secondCertified:stat(second),rev,alias,zeroRatioNonzeroNumerator,staleDisagree};
if(Math.sign(5*10-4*15)!==-1||Math.sign(5-4)!==1)throw Error("counterexample");
console.log(JSON.stringify(out,null,2));
