const X=[-1,1], st=new Set(["1,0,0"]);
const move=(s,x)=>{const [q,n,last]=s.split(",").map(Number);return n===4||(n>=1&&(last===x)===(q===1))?[x,0,0].join(","):[q,n+1,x].join(",")};
for(const s of st)for(const x of X)st.add(move(s,x));
const ids=[...st], all=(1<<ids.length)-1;
const m=X.map(x=>ids.map(s=>1<<ids.indexOf(move(s,x))));
function I(a,c){let r=0;for(let i=0;i<ids.length;i++)if((a>>i)&1)r|=m[c][i];return r}
const bit=(x,i)=>(x>>i)&1;
function F(x,n,k){let a=all,b=0;for(let i=n-1;i>=0;i--){const c=bit(x,i);b=I(b,c)|(i>=k?I(a,1-c):0);a=I(a,c)}return a|b;}
const one=a=>a!==0&&(a&(a-1))===0&&ids[Math.log2(a)].split(",")[1]==="0";
function validate(x,n,k,m0){let direct=new Set();for(const t of ids)
 for(let j=-1;j<n-k;j++){let s=t;for(let i=0;i<n;i++)s=move(s,X[bit(x,n-i-1)^(i===j)]);direct.add(s)}
 const mask=[...direct].reduce((z,s)=>z|(1<<ids.indexOf(s)),0);
 if(mask!==m0)throw Error("replay");return [...direct];
}
function fmt(w,n){return w.toString(2).padStart(n,"0").replaceAll("0","-").replaceAll("1","+");}
const out={};for(let k=0;k<=5;k++){
 out[k]=null;
 for(let n=k+1;n<=12;n++){
  let found=0,example;
  for(let w=0;w<(1<<n);w++){const a=F(w,n,k);if(one(a)){
   if(found===0)example={w:fmt(w,n),terminal:validate(w,n,k,a)[0]};found++;
  }}
  if(found){out[k]={n,found,example};break}
 }
}
const anchor=17; // +---+ is 10001.
const ctrl=F(anchor,5,5);if(!one(ctrl)||out[0]!==null)throw Error("fixture");
console.log(JSON.stringify({n_states:ids.length,results:out,exact_anchor:validate(anchor,5,5,ctrl)},null,2));