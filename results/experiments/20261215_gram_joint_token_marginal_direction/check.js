// Run with Node.js. Complete weighted synthetic fixture.
const R=[[.05,.40,.35,.20],[.35,.10,.05,.50]];
const fix=R[0].map((x,i)=>(x+R[1][i])/2), fact=[.18,.27,.22,.33];
const variants={fixed:[fix,fix],factorized:[fact,fact],regime:R,rotated:[R[1],R[0]]};
function score(v){
 const o={top1:0,direction:0,ampMarginal:0,directionOfTop1:0,ll_joint:0,ll_sign:0,ll_amp_cond:0,
          signHit:[0,0],signMass:[0,0]};
 for(let g=0;g<2;g++){
  const p=v[g]; const max=p.indexOf(Math.max(...p));
  const signP=[p[0]+p[1],p[2]+p[3]];
  const sign=+(signP[1]>signP[0]);const amp=+(p[1]+p[3]>.5);
  for(let y=0;y<4;y++){
   const k=y>>1,w=R[g][y]/2;
   o.top1+=w*(y===max);o.direction+=w*(k===sign);o.directionOfTop1+=w*(k===(max>>1));
   o.ampMarginal+=w*((y%2)===amp);o.signHit[k]+=w*(k===sign);o.signMass[k]+=w;
   o.ll_joint-=w*Math.log(p[y]);o.ll_sign-=w*Math.log(signP[k]);o.ll_amp_cond-=w*Math.log(p[y]/signP[k]);
  }
 }
 o.balancedDirection=.5*(o.signHit[0]/o.signMass[0]+o.signHit[1]/o.signMass[1]);
 if(Math.abs(o.ll_joint-o.ll_sign-o.ll_amp_cond)>1e-12)throw Error('chain rule contradicted');
 return o;
}
const out=Object.fromEntries(Object.entries(variants).map(([k,p])=>[k,score(p)]));
console.log(JSON.stringify(out,null,2));
