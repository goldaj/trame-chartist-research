function run(){
let P=[[4,4,1,1],[1,1,4,4]],Q=[[1,4,1,4],[4,1,4,1]],sum=a=>a.reduce((x,y)=>x+y,0);function A(x){if(!x)throw Error("fixture")}
function ba(p,q,b){A(sum(p)===10&&sum(p.map((v,i)=>v*q[i]))===25);return sum(p.map((v,i)=>v*(b[i]?q[i]:5-q[i])))} // denominator 50
let e=[0,1,0,1],ec=e.map(v=>1-v),sc=[];for(let i=0;i<2;i++)for(let j=0;j<2;j++){let p=P[i],q=Q[j],old=ba(p,q,e),ne=ba(p,q,ec);A(old+ne===50);sc.push({profile:i,conditional:j,old:old/50,new:ne/50,router:(i===0?old:ne)/50,oracle:Math.max(old,ne)/50,random:(old+ne)/100})}
let checks=0,minpair=1,maxpair=0;for(let p of P)for(let mask=0;mask<16;mask++){let b=e.map((v,i)=>v^((mask>>i)&1)),x=ba(p,Q[0],b),y=ba(p,Q[1],b);A(x+y===50);checks++;minpair=Math.min(minpair,Math.min(x,y)/50);maxpair=Math.max(maxpair,Math.min(x,y)/50)}
let mix=[];for(let i of [0,1])for(let w=0;w<=4;w++){let p=P[i],a=ba(p,Q[0],e),b=ba(p,Q[1],e),old=(w*a+(4-w)*b)/200,ne=1-old;A(Math.abs(old+ne-1)<1e-14);mix.push({profile:i,q0_weight:w/4,old,new:ne,router:i===0?old:ne,oracleRegime:.8,oracleState:Math.max(old,ne),random:.5})}
return {fixtures:"PASS",scenarios:sc,selectors:checks,minpair,maxpair,mixtures:mix}}
if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(run(),null,2));