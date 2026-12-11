function run(){
function cut(s,typed=true){
  let q=[],deep=false,outer=0;
  for(let i=0;i<s.length;i++){
    const x=s[i]; if(!x){q=[];deep=false;continue;}
    const k=Math.abs(x);
    if(x>0){
      if(typed&&q.includes(k)){q=[];deep=false;}
      if(!q.length)outer=k;
      q.push(k); if(q.length>=2)deep=true;
    }else if(!q.length||(typed&&q.at(-1)!==k)){q=[];deep=false;}
    else{
      q.pop(); if(!q.length&&deep)return [i+1,outer];
    }
  }
  return [0,0];
}
function eq(a,b){return a[0]===b[0]&&a[1]===b[1]}
function check(ok){if(!ok)throw Error("fixture failed")}
const a=[1,2,-2,-1],b=[1,2,-1,-2];
check(eq(cut(a),[4,1])&&eq(cut(b),[0,0])&&eq(cut(b,false),[4,1]));
check(eq(cut([1,2,0,-2,-1]),[0,0]));
const m=[1,2,-1,-2];
const c={words:4**8,closed:0,untyped:0,only_untyped:0,only_typed:0};
for(let n=0;n<c.words;n++){
  let k=n;const s=Array.from({length:8},()=>{const v=m[k%4];k=Math.floor(k/4);return v;});
  let x=cut(s),y=cut(s,false);
  c.closed+=+(x[0]>0);c.untyped+=+(y[0]>0);c.only_untyped+=+(y[0]>0&&!x[0]);c.only_typed+=+(x[0]>0&&!y[0]);
  const z=cut(s.map(v=>Math.sign(v)*(3-Math.abs(v))));
  check(z[0]===x[0]&&(!x[0]||z[1]+x[1]===3));
  if(x[0])check(eq(x,cut(s.slice(0,x[0]).concat([1,2,-1,-2]))));
}
return c;
}
console.log(JSON.stringify(run(), null, 2));
