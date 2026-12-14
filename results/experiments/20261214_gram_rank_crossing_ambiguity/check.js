const A=[[1,1,0,1],[1,-1,0,1],[1,0,-1,1],[1,0,1,1]], U=[1,0,0,1];
const mul=([a,b,c,d],[e,f,g,h])=>[a*e+b*g,a*f+b*h,c*e+d*g,c*f+d*h];
const p=w=>w.reduce((m,i)=>mul(m,A[i]),U),sign=m=>Math.sign(m[0]-m[3]),same=(x,y)=>x.every((z,i)=>z===y[i]);
const path=[[0,1,0],[1,0,1]], signed=(sites,code)=>sites.map((i,k)=>2*i+((code>>k)&1));
const states=[...path.flatMap(v=>Array.from({length:8},(_,k)=>signed(v,k)))];
const contexts=[[],...A.map((_,i)=>[i]),...A.flatMap((_,i)=>A.map((_,j)=>[i,j]))];
const info={contexts:0,uniform_order_disagreements:0,uniform_sign_opposed:0,ambiguous_all_leg_signs:0,strictly_opposed_all_leg_signs:0,robust_zero:0,robust_nonzero:0},fixtures={};
for(const x of contexts)for(const y of contexts){
 info.contexts++;const F=w=>p([...x,...w,...y]);
 const up=path.map(v=>F(signed(v,0))),dn=path.map(v=>F(signed(v,7)));
 info.uniform_order_disagreements+=+(!same(up[0],up[1])||!same(dn[0],dn[1]));
 info.uniform_sign_opposed+=+(sign(up[0])*sign(dn[0])<0);
 const ss=states.map(w=>sign(F(w))), q=new Set(ss);
 if(q.size===1){if(q.has(0))info.robust_zero++;else info.robust_nonzero++;}
 else info.ambiguous_all_leg_signs++;
 if(q.has(-1)&&q.has(1)){
  info.strictly_opposed_all_leg_signs++;
  fixtures.opposite??={prefix:x,suffix:y,min:states[ss.indexOf(-1)],plus:states[ss.indexOf(1)]};
 }
}
const bare=states.map(p);
if(info.uniform_order_disagreements!==0)throw Error('same-sign braid identity');
console.log(JSON.stringify({info,fixtures,n_minimal_order_paths:2,signed_states:states.length,unique_bare_matrices:new Set(bare.map(v=>v.join(','))).size,uniform_positive:p(signed(path[0],0)),uniform_negative:p(signed(path[0],7))},null,2));