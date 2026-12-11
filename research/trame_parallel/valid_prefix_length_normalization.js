function run(){
const d=[["0","10","11"],["1","00","01"]];
const ent=q=>-q.reduce((v,p)=>v+p*Math.log2(p),0);
const dot=(a,b)=>a.reduce((z,x,i)=>z+x*b[i],0);
const result={};
for(const p of [.1,.2,.5,.8,.9]){
 const prob=d.map(ws=>ws.map(w=>[...w].reduce((r,x)=>r*(x==="1"?p:1-p),1)));
 const eta=prob[0][2],psi=prob[1][2],q=eta/(eta+1-psi);
 if(Math.abs(q-((1-q)*eta+q*psi))>1e-14)throw Error("stationarity");
 const L=prob.map((w,i)=>dot(w,d[i].map(s=>s.length))),H=prob.map(ent);
 const n=(1-q)*L[0]+q*L[1],b=(1-q)*H[0]+q*H[1],hb=ent([p,1-p]);
 if(Math.abs(H[0]/L[0]-hb)>1e-14||Math.abs(b/n-hb)>1e-14)throw Error("normalization");
 result[p]={policy_1_weight:q,fixed_bits_per_token:H[0],adaptive_bits_per_token:b,
    fixed_mean_length:L[0],adaptive_mean_length:n,bits_per_original_input:hb};
}
return result;
}
console.log(JSON.stringify(run(), null, 2));
