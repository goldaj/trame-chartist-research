const run=()=>{
let state=20261215;
function rnd(){state^=state<<13;state^=state>>>17;state^=state<<5;return (state>>>0)/4294967296;}
const out={};
for(const mode of ['shared','independent','mixed']){
const z=1.959963984540054,tc=2.001;
const m=out[mode]={n:2000,naive_inside:0,cluster_inside:0,naive_width_sum:0,cluster_width_sum:0};
for(let rep=0;rep<m.n;rep++){
 const G=[];
 for(let d=0;d<60;d++){
 const same=mode==="shared"||(mode==="mixed"&&rnd()<.5);
 let y=0;if(same)y=rnd()<.5?24:0;else for(let i=0;i<24;i++)y+=rnd()<.5;
 G.push(y/24);
 }
 const n=1440,p=G.reduce((s,x)=>s+x,0)/60;
 const wc=(p+z*z/(2*n))/(1+z*z/n);
 const wd=z*Math.sqrt(p*(1-p)/n+z*z/(4*n*n))/(1+z*z/n);
 const cd=tc*Math.sqrt(G.reduce((s,x)=>s+(x-p)**2,0)/(59*60));
 m.naive_inside+=Math.abs(wc-.5)<=wd;m.cluster_inside+=Math.abs(p-.5)<=cd;
 m.naive_width_sum+=wd*2;m.cluster_width_sum+=cd*2;
}
}
return out;
};
console.log(JSON.stringify(run(),null,2));
