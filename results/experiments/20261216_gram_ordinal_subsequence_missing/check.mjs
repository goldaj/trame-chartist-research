const assert=x=>{if(!x)throw Error("assertion failed")};
function lens(a){
 function length(a){
  const d=a.map(()=>1);for(let i=0;i<a.length;i++)for(let j=0;j<i;j++)if(a[j]<a[i])d[i]=Math.max(d[i],d[j]+1);
  return Math.max(...d);
 }
 return [length(a),length(a.map(x=>-x))];
}
function run(){
 let checks=0,certified=0,false_cert_drop=0,drop_impossible=0,false_sign_bound=0,exact={0:0,1:0,2:0,3:0},fixtures={};
 for(let i=0;i<6;i++)for(let j=i+1;j<6;j++)for(let n=0;n<256;n++){
  let a=n.toString(4).padStart(4,"0").split("").map(Number), seen=new Set(), up=[],down=[];
  let x=Array(6).fill(null), k=0;
  for(let z=0;z<6;z++)if(z!==i&&z!==j)x[z]=a[k++];
  for(let p=0;p<4;p++)for(let q=0;q<4;q++){
   const y=x.slice();y[i]=p;y[j]=q;let [u,d]=lens(y);up.push(u);down.push(d);seen.add(Math.sign(u-d));
  }
  let lo=Math.min(...up)-Math.max(...down),hi=Math.max(...up)-Math.min(...down);
  const witness=[-1,0,1].filter(z=>z<0?lo<0:z>0?hi>0:lo<=0&&hi>=0);
  assert([...seen].every(z=>witness.includes(z)));
  let [u,d]=lens(a), z=Math.sign(u-d);checks++;certified+=seen.size===1;exact[seen.size]++;
  false_cert_drop+=seen.size!==1||!seen.has(z);
  drop_impossible+=!seen.has(z);false_sign_bound+=witness.length!==seen.size;
  if(!seen.has(z)&&!fixtures.dropped)fixtures.dropped={observed:x,drop:z,possible:[...seen].sort()};
  if(witness.length!==seen.size&&!fixtures.independent)fixtures.independent={observed:x,exact:[...seen].sort(),bound:witness};
 }
 return {checks,certified,drop_not_certified:false_cert_drop,drop_impossible,false_sign_bound,exact,fixtures};
}
console.log(JSON.stringify(run(),null,2));
