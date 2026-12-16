const steps=[-2,-1,0,1,2], paths=[];
function enum4(a=[]){
 if(a.length===4){
  paths.push([a.reduce((s,v)=>s+v,0),a.reduce((s,v)=>s+Math.abs(v),0),Math.sign(a.reduce((s,v)=>s+Math.sign(v),0))]);
  return;
 }
 for(const v of steps)enum4([...a,v]);
}
enum4();
const maps=[new Map(),new Map(),new Map()];let wrong=0,flipped=0;
for(const [x,a,v] of paths)for(const [y,b,w] of paths){
 const k=[x+","+y,[x,y,a+b].join(","),[x,y,a+b,a].join(",")], tok=(v+1)*3+w+1;
 if(Math.sign(x)!==v||Math.sign(y)!==w)wrong++;
 if(Math.sign(x)*v<0||Math.sign(y)*w<0)flipped++;
 for(let i=0;i<3;i++){
  const m=maps[i], p=m.get(k[i])??[0,0];p[0]++;p[1]|=1<<tok;m.set(k[i],p);
 }
}
const stat=m=>({buckets:m.size, certified:[...m.values()].filter(([,bits])=>!(bits&(bits-1))).reduce((s,[n])=>s+n,0)});
const q=maps.map(stat);
if(paths.length!==625||q[2].certified<q[1].certified||q[1].certified<q[0].certified)throw Error("fixture");
if(!paths.some(row=>row[0]===0&&row[1]===4&&row[2]===1)||!paths.some(row=>row[0]===0&&row[1]===4&&row[2]===-1))throw Error("collision");
console.log(JSON.stringify({n:paths.length**2,q,wrong,flipped},null,2));
