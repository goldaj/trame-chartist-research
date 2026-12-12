function tokens(ds){
 let open=null,out=[];
 for(let i=0;i<ds.length;i++){
  const z=ds[i];
  if(z==null){open=null;continue;}
  const [big,micro]=z;
  if(!open){
   if(big*micro<0)open={start:i,sgn:Math.sign(micro),cost:Math.min(Math.abs(big),Math.abs(micro))};
   continue;
  }
  open.cost-=open.sgn*micro;
  if(open.cost<=0){out.push([i,i-open.start+1,open.sgn]);open=null;}
  else if(i-open.start===3)open=null;
 }
 return out;
}
const a=[[8,-2],[2,-1],[1,-1]],b=[[8,-5],[2,-1],[1,-1]],c=[[8,-2],[2,1],[1,-1]];
const eq=(a,b)=>JSON.stringify(a)===JSON.stringify(b);
if(!eq(tokens(a),[[2,3,-1]])||tokens(b).length||tokens(c).length||tokens([a[0],null,a[1]]).length)throw Error();
const states=[[2,-1],[-2,1],[2,1],[-2,-1],[0,0],null];
let inputs=0,endings=0;
function all(s,n){
 if(n){for(const x of states)all([...s,x],n-1);return;}
 const z=tokens(s);inputs++;endings+=z.length;
 if(!eq(tokens(s.map(x=>x&&x.map(w=>w*50))),z))throw Error("scale");
 for(let i=0;i<=s.length;i++)if(!eq(tokens(s.slice(0,i)),z.filter(e=>e[0]<i)))throw Error("prefix");
}
all([],7);
console.log(JSON.stringify({inputs,endings}));