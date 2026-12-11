function run(){
function cut(s,{unique,matched,requireBoth}){
  let q=[],deep=false,outer=0;
  for(let i=0;i<s.length;i++){
    const x=s[i]; if(!x){q=[];deep=false;continue;}
    const k=Math.abs(x);
    if(x>0){
      if(unique&&q.includes(k)){q=[];deep=false;}
      if(!q.length)outer=k;
      q.push(k); if(q.length>=2&&(!requireBoth||q.includes(1)&&q.includes(2)))deep=true;
    }else if(!q.length||(matched&&q.at(-1)!==k)){q=[];deep=false;}
    else{
      q.pop(); if(!q.length&&deep)return [i+1,outer];
    }
  }
  return [0,0];
}
const arms={primary:{unique:true,matched:true,requireBoth:true},
  no_type_check:{unique:true,matched:false,requireBoth:true},
  allow_repeat:{unique:false,matched:true,requireBoth:true},
  two_types_only:{unique:false,matched:false,requireBoth:true},
  untyped_legacy:{unique:false,matched:false,requireBoth:false}};
const names=Object.keys(arms),a=[1,2,-1,-2],C={};
if(cut(a,arms.primary)[0]!==0||cut(a,arms.no_type_check)[0]!==4)throw Error("crossed fixture");
for(const k of names)C[k]={closed:0,only_arm:0,only_primary:0,clock_difference_both:0};
for(let n=0;n<4**8;n++){
  let k=n;const s=Array.from({length:8},()=>{const v=[1,2,-1,-2][k%4];k=Math.floor(k/4);return v;});
  const p=cut(s,arms.primary)[0];
  for(const name of names){
    const t=cut(s,arms[name])[0],c=C[name];c.closed+=+(t>0);c.only_arm+=+(t>0&&!p);
    c.only_primary+=+(p>0&&!t);c.clock_difference_both+=+(t>0&&p>0&&t!==p);
  }
}
return C;
}
console.log(JSON.stringify(run(), null, 2));
