/* Compare bounded perfect matching with immediate nearest matching. */
function compatible(w,i,j,typed){
  return Math.floor(w[i]/3)!==Math.floor(w[j]/3)&&Math.abs(i-j)<=3&&(!typed||Math.abs(w[i]%3-w[j]%3)<=1);
}
function exact(w,typed=true){
  if(w.length%2)return false;
  const walk=(mask)=>{
    if(!mask)return true;
    const i=Math.log2(mask&-mask);
    for(let j=i+1;j<w.length;j++)if((mask>>j&1)&&compatible(w,i,j,typed)&&walk(mask^(1<<i)^(1<<j)))return true;
    return false;
  };
  return walk((1<<w.length)-1);
}
function nearest(w){
  const u=[];
  for(let i=0;i<w.length;i++){
    let j=u.length-1;
    while(j>=0&&!compatible(w,u[j],i,true))j--;
    if(j>=0)u.splice(j,1);else u.push(i);
  }
  return !u.length;
}
function first(w,f){
  for(let end=4;end<=w.length;end+=2)if(f(w.slice(0,end)))return end;
  return 0;
}
function audit(){
  const m={n:0,exact:0,nearest:0,untyped:0,exact_vs_nearest_close_diff:0,exact_vs_untyped_close_diff:0};
  const witnesses={};
  for(let k=0;k<6**6;k++){
    const w=Array.from({length:6},(_,i)=>Math.floor(k/6**(5-i))%6);
    const a=first(w,exact),b=first(w,nearest),c=first(w,x=>exact(x,false));
    if((b&&(!a||b<a))||(a&&(!c||a<c)))throw Error("inclusion");
    m.n++;m.exact+=!!a;m.nearest+=!!b;m.untyped+=!!c;
    m.exact_vs_nearest_close_diff+=a!==b;m.exact_vs_untyped_close_diff+=a!==c;
    if(a&&!b&&!witnesses.exact_not_nearest)witnesses.exact_not_nearest={w,cuts:[a,b,c]};
    if(c&&!a&&!witnesses.untyped_not_exact)witnesses.untyped_not_exact={w,cuts:[a,b,c]};
    if(a&&first(w.slice(0,a),exact)!==a)throw Error("backdating");
  }
  if(!witnesses.exact_not_nearest||!witnesses.untyped_not_exact)throw Error("controls fail");
  return {counts:m,witnesses};
}
if(typeof process!=="undefined")console.log(JSON.stringify(audit(),null,2));
