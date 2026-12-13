function run(){
  function options(s){return {policy:s.policy, pending:[...s.pending], tokens:s.tokens.map(t=>({...t})), resetAfter:s.resetAfter}}
  function push(state,x,i){
    state.pending.push(x);
    const n=state.pending.length;
    if(n===5||(n>=2&&(state.pending[n-2]===x)===(state.policy===1))){
      state.tokens.push({start:i-n+1,end:i,rule:state.policy,direction:x});
      state.policy=state.resetAfter?1:x;state.resetAfter=false;state.pending=[];
    }
  }
  const metrics={};
  for(const name of ["forget_prefix","forget_previous","forget_all"]){metrics[name]={different:0,missing:0,extra:0,same_end_other_rule:0,same_end_other_start:0};}
  let pairs=0;
  for(let v=0;v<(1<<12);v++){
    const a=Array.from({length:12},(_,i)=>(v&(1<<i))?1:-1);
    const whole={policy:1,pending:[],tokens:[],resetAfter:false};
    a.forEach((s,i)=>push(whole,s,i));
    const W=new Map(whole.tokens.map(t=>[t.end,t]));
    for(let k=1;k<12;k++){
      pairs++;
      const part={policy:1,pending:[],tokens:[],resetAfter:false};
      for(let i=0;i<k;i++)push(part,a[i],i);
      for(const [i,t] of part.tokens.entries())if(JSON.stringify(t)!==JSON.stringify(whole.tokens[i]))throw Error("prefix rewrite");
      for(const name of ["resume","forget_prefix","forget_previous","forget_all"]){
        const s=options(part);
        if(name==="forget_prefix"||name==="forget_all")s.pending=[];
        if(name==="forget_previous"||name==="forget_all"){
          if(s.pending.length)s.resetAfter=true;else s.policy=1;
        }
        for(let i=k;i<12;i++)push(s,a[i],i);
        const same=JSON.stringify(s.tokens)===JSON.stringify(whole.tokens);
        if(name==="resume"){if(!same)throw Error("resume");continue;}
        metrics[name].different+=Number(!same);
        const A=new Map(s.tokens.map(t=>[t.end,t]));
        for(const [j,t] of W){
          const u=A.get(j);
          if(!u)metrics[name].missing++;
          else {metrics[name].same_end_other_rule+=Number(t.rule!==u.rule);metrics[name].same_end_other_start+=Number(t.start!==u.start);}
        }
        for(const j of A.keys())if(!W.has(j))metrics[name].extra++;
      }
    }
  }
  return {words:4096,pairs,metrics};
}
console.log(JSON.stringify(run(),null,2));
