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
const key=([a,b])=>a+(all+1)*b;
const q=[[all,0,""]], S=new Set([key(q[0])]);
for(let i=0;i<q.length;i++){
 const [a,b,w]=q[i];
 for(let c=0;c<2;c++){
  const n=I(a,c),p=I(b,c)|I(a,1-c),k=key([n,p]);
  if(!S.has(k)){
    if(q.length>=150000)throw Error("cap reached, incomplete proof");
    S.add(k); q.push([n,p,w+(c?"+":"-")]);
  }
 }
}
function directTrans(a,b,c){
  const n=new Set(),p=new Set();
  for(let i=0;i<ids.length;i++){
   if((a>>i)&1){n.add(move(ids[i],X[c]));p.add(move(ids[i],X[1-c]));}
   if((b>>i)&1)p.add(move(ids[i],X[c]));
  }
  const mask=s=>[...s].reduce((x,t)=>x|(1<<ids.indexOf(t)),0);
  return [mask(n),mask(p)];
}
const out={};
for(const [a,b,w] of q)for(let c=0;c<2;c++){
 const [n,p]=directTrans(a,b,c);
 if(n!==I(a,c)||p!==(I(b,c)|I(a,1-c))||!S.has(key([n,p]))) throw Error("not closed");
}
if(q[0][1]!==0||q.slice(1).some(x=>x[1]===0))throw Error("nonempty prefix not certified");
for(let k=1;k<=3;k++){
 const success=[],sizes=new Set();
 for(const [a,b,w] of q.slice(1))for(let v=0;v<(1<<k);v++){
  let z=a|b;for(let i=k-1;i>=0;i--)z=I(z,bit(v,i));
  sizes.add(z.toString(2).replaceAll("0","").length);
  if(one(z))success.push({prefix:w,suffix:fmt(v,k),terminal:ids[Math.log2(z)]});
 }
 out[k]={tests:(q.length-1)*(1<<k),accepted:success.length,min_states:Math.min(...sizes),example:success[0]??null};
}
const old="+---+-----+", x=parseInt(old.replaceAll("+","1").replaceAll("-","0"),2); const oldMask=F(x,old.length,3);
if(!one(oldMask)||out[3].accepted<1||validate(x,old.length,3,oldMask).length!==1)throw Error("positive fixture");
for(let k=1;k<=3;k++){const a=out[k].example;if(!a)continue;const w=a.prefix+a.suffix,x=parseInt(w.replaceAll("+","1").replaceAll("-","0"),2),m0=F(x,w.length,k);if(!one(m0)||validate(x,w.length,k,m0)[0]!==a.terminal)throw Error("witness");}
console.log(JSON.stringify({n_states:ids.length,closed_pairs:q.length,verified_edges:2*q.length,max_shortest_prefix:Math.max(...q.map(x=>x[2].length)),by_trusted_suffix:out},null,2));