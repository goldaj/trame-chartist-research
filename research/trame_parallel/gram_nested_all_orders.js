function run(){
const initial=()=>({q:[],d:false,outer:0,end:0});
function advance(S,slot,order,t){
  const u={...S,q:[...S.q]};
  if(u.end)return u;
  for(const j of order){
    const e=slot[j];if(!e)continue;
    if(e>0){
      if(u.q.includes(j+1))return null;
      if(!u.q.length)u.outer=j+1;
      u.q.push(j+1);u.d||=u.q.length===2;
    }else{
      if(u.q.at(-1)!==j+1)return null;
      u.q.pop();if(!u.q.length&&u.d){u.end=t;return u;}
    }
  }
  return u;
}
function cut(path,skip=false){
  let states=[initial()];
  for(let i=0;i<path.length;i++){
    const slot=path[i];
    if(slot===null){states=[initial()];continue;}
    const tie=slot[0]&&slot[1];
    if(skip&&tie)continue;
    const map=new Map();
    for(const s of states)for(const o of (tie?[[0,1],[1,0]]:[[0,1]])){
      const u=advance(s,slot,o,i+1);
      if(u)map.set(JSON.stringify(u),u);
    }
    states=map.size?[...map.values()]:[initial()];
    if(states.every(v=>v.end)){
      if(states.some(v=>v.end!==i+1))return [0,0];
      const tags=new Set(states.map(v=>v.outer));
      return [i+1,tags.size===1?[...tags][0]:0];
    }
  }
  return [0,0];
}
function check(v){if(!v)throw Error("fixture failed")}
const eq=(a,b)=>a[0]===b[0]&&a[1]===b[1];
const witness=[[1,1],[-1,-1]];
check(eq(cut(witness),[2,0])&&eq(cut(witness,true),[0,0]));
const alpha=[-1,0,1].flatMap(a=>[-1,0,1].map(b=>[a,b]));
const C={words:9**5,skip_ties:0,admissible_clock:0,neutral_type:0,admissible_only:0,skip_only:0};
for(let n=0;n<C.words;n++){
 let k=n;const s=Array.from({length:5},()=>{const v=alpha[k%9];k=Math.floor(k/9);return v;});
 const z=cut(s),w=cut(s,true),rev=cut(s.map(x=>[x[1],x[0]]));
 check(rev[0]===z[0]&&rev[1]===(z[1]?3-z[1]:0));
 if(s.every(x=>!(x[0]&&x[1])))check(eq(z,w));
 if(z[0])check(eq(z,cut(s.slice(0,z[0]).concat([[-1,-1]]))));
 C.skip_ties+=+(w[0]>0);C.admissible_clock+=+(z[0]>0);
 C.neutral_type+=+(z[0]>0&&!z[1]);C.admissible_only+=+(z[0]>0&&!w[0]);C.skip_only+=+(w[0]>0&&!z[0]);
}
return C;
}
console.log(JSON.stringify(run(), null, 2));
