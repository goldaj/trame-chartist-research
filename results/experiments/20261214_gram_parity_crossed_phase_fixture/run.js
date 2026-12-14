const rng=s=>()=>{s^=s<<13;s^=s>>>17;s^=s<<5;return (s>>>0)/4294967296};
function draw(seed,mode){
 const r=rng(seed);
 return Array.from({length:25000},()=>{
  const latent=r()<.5?1:-1;const randphase=r()<.5?1:-1;
  const phase=mode==='fixed'?1:mode==='inverted'?-1:randphase;
  const marker=r()<.8?phase:-phase;const placebo=r()<.5?1:-1;
  const y=(r()<.72?latent:-latent)>0;
  let e=0,o=0;for(let i=0;i<24;i++){const bit=+(r()<.5+.18*phase*latent*(i%2?-1:1));if(i%2)o+=bit;else e+=bit;}
  return {e,o,y,marker,placebo};
 });
}
const tr=draw(16517204,'fixed');
function fit(separate){
 const a=Array.from({length:2},()=>Array.from({length:2},()=>[1,1]));
 for(const {e,o,y} of tr){const k=+y;if(separate){a[k][0][0]+=e;a[k][0][1]+=12-e;a[k][1][0]+=o;a[k][1][1]+=12-o;}
 else {for(let j=0;j<2;j++){a[k][j][0]+=e+o;a[k][j][1]+=24-e-o;}}}
 return a.map(x=>x.map(p=>p.map(c=>Math.log(c/(p[0]+p[1])))));
}
const fixed=fit(false),parity=fit(true);
function vote(e,o,db){return (e*(db[1][0][0]-db[0][0][0])+(12-e)*(db[1][0][1]-db[0][0][1])+o*(db[1][1][0]-db[0][1][0])+(12-o)*(db[1][1][1]-db[0][1][1]))>0;}
const out={};
for(const m of ['fixed','inverted','random']){
 const te=draw(491176495,m);
 for(const a of ['iid','normal','crossed','marker','placebo']){
  let tp=0,tn=0,p=0,n=0;
  for(const {e,o,y,marker,placebo} of te){
   const inv=a==='crossed'||a==='marker'&&marker<0||a==='placebo'&&placebo<0;
   const q=vote(inv?o:e,inv?e:o,a==='iid'?fixed:parity);
   if(y){p++;tp+=+q;}else{n++;tn+=+!q;}
  }
  out[m+'_'+a]={ba:(tp/p+tn/n)/2,p,n};
 }
}
console.log(JSON.stringify(out,null,2));