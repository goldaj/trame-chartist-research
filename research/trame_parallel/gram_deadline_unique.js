/* Unique versus arbitrary deadline matching, with enumeration capped at two. */
function compatible(w,i,j){
  return Math.floor(w[i]/3)!==Math.floor(w[j]/3)&&Math.abs(i-j)<=3&&Math.abs(w[i]%3-w[j]%3)<=1;
}
function count(w){
  function solve(mask){
    if(!mask)return 1;
    const i=Math.log2(mask&-mask);
    let n=0;
    for(let j=i+1;j<w.length;j++)if((mask>>j&1)&&compatible(w,i,j)){
      n+=solve(mask^(1<<i)^(1<<j));
      if(n>=2)return 2;
    }
    return n;
  }
  return solve((1<<w.length)-1);
}
function near(w){
  const u=[];
  for(let i=0;i<w.length;i++){
    let j=u.length-1;
    while(j>=0&&!compatible(w,u[j],i))j--;
    if(j>=0)u.splice(j,1);else u.push(i);
  }
  return !u.length;
}
function parse(w){
  let a=0,b=0,c=0;
  for(let k=4;k<=w.length;k+=2){
    const p=w.slice(0,k),n=count(p);
    if(!a&&n)a=k;
    if(!b&&n===1)b=k;
    if(!c&&near(p))c=k;
  }
  return [a,b,c];
}
function audit(){
  const m={n:0,absent:0,same:0,later_unique:0,never_unique:0,nearest_without_unique:0};
  const examples={};
  for(let k=0;k<6**8;k++){
    const w=Array.from({length:8},(_,i)=>Math.floor(k/6**(7-i))%6);
    const [a,b,c]=parse(w);
    if(b&&(!a||b<a)||c&&(!a||c<a))throw Error("inclusion");
    const s=!a?"absent":a===b?"same":b?"later_unique":"never_unique";
    m.n++;m[s]++;
    if(c&&!b)m.nearest_without_unique++;
    if(s!=="absent"&&!(s in examples)){
      examples[s]={w,cuts:[a,b,c],alternatives:[4,6,8].map(n=>count(w.slice(0,n)))};
      if(b&&parse(w.slice(0,b))[1]!==b)throw Error("prefix");
    }
  }
  if(!m.later_unique||!m.never_unique||!m.nearest_without_unique)throw Error("distinctness");
  return {counts:m,examples};
}
if(typeof process!=="undefined")console.log(JSON.stringify(audit(),null,2));
