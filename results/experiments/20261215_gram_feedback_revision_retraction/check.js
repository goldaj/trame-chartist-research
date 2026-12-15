'use strict';
function ok(c){if(!c)throw Error('assertion')}
const eq=(a,b)=>JSON.stringify(a)===JSON.stringify(b);
const bits=x=>Array.from({length:4},(_,i)=>(x>>i)&1);
function stream(c,y,flip,delay,mode,cap=7,redelivery=false){
 const state=[],bank=[[1,1],[1,1]],history=[],mass=[];
 let duplicate=0;
 for(let t=0;t<=cap;t++){
  for(let i=0;i<4;i++){
   const first=i+1,rep=first+delay[i],dest=c[i];
   const events=[];
   if(t===first)events.push([0,mode==='backdate'?y[i]^flip[i]:y[i]]);
   if(t===rep&&flip[i]&&mode!=='backdate')events.push([1,y[i]^1]);
   if(t===rep&&flip[i]&&redelivery)events.push([0,y[i]]);
   if(t===first&&redelivery)events.push([0,y[i]]);
   for(const [rev,a] of events){
    const old=state[i];
    if(mode==='correct'&&old&&rev<=old[0]){duplicate++;continue;}
    if(mode==='correct'&&old)bank[dest][old[1]]--;
    state[i]=[rev,a];bank[dest][a]++;
   }
  }
  const b=bank[c[t%4]];
  history.push([...b]);mass.push(bank.flat().reduce((s,x)=>s+x,0)-4);
  if(mode==='correct')ok(mass[t]===Math.min(t,4));
 }
 return {history,mass,duplicate};
}
const p1=x=>x[1]/(x[0]+x[1]);
function go(){
 let runs=0,forecast=0,changedPost=0,changedBack=0,inflated=0,prefix=0,withoutDuplicate=0;
 for(let a=0;a<16;a++)for(let b=0;b<16;b++)for(let r=0;r<16;r++)for(let d=0;d<16;d++){
  const c=bits(a),y=bits(b),f=bits(r),l=bits(d).map(x=>x+1);
  const x=stream(c,y,f,l,'correct'), dup=stream(c,y,f,l,'correct',7,true),
        dbl=stream(c,y,f,l,'double'), past=stream(c,y,f,l,'backdate');
  ok(eq(x.history,dup.history)&&eq(x.mass,dup.mass));withoutDuplicate++;
  const k=l.map((v,i)=>f[i]?i+1+v:8).reduce((a,b)=>Math.min(a,b),8);
  const z=stream(c,y,[0,0,0,0],l,'correct');
  ok(eq(x.history.slice(0,k),z.history.slice(0,k)));prefix++;
  ok(dbl.mass[7]===4+f.reduce((a,b)=>a+b,0));
  for(let t=0;t<=7;t++){
   changedPost+=Number(p1(x.history[t])!==p1(dbl.history[t]));
   changedBack+=Number(p1(x.history[t])!==p1(past.history[t]));
   inflated+=Number(dbl.mass[t]>x.mass[t]);forecast++;
  }
  runs++;
 }
 return {runs,forecasts_structural:forecast,altered_prob_when_counting_revision_twice:changedPost,altered_prob_when_backdating:changedBack,inflated_training_mass_origins:inflated,prefix_checks:prefix,stale_replay_checks:withoutDuplicate};
}

console.log(JSON.stringify(go(),null,2));
