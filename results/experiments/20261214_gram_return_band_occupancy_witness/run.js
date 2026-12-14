const rng=(seed)=>()=>{seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return (seed>>>0)/4294967296};
const e=1e-8;
const cuts=[[[-e,0],[-e,0],[-e,0]],[[-1,1],[-1,1],[-1,1]],[[-4,4],[-1,1],[-1,1]]];
function fixture(seed){const u=rng(seed);return Array.from({length:20000},()=>{let x=0,out=false,event=false,v=[];
for(let j=1;j<=12;j++){x+=u()*6-3; if(out&&Math.abs(x)<=1)event=true;if(Math.abs(x)>=4)out=true;if(j===3||j===7||j===12)v.push(x);}return {v,event};});}
const tr=fixture(147239816),te=fixture(773195);
const cut=(vs,p)=>vs.slice().sort((a,b)=>a-b)[Math.floor(vs.length*p)];
cuts.push([0,1,2].map(j=>{const x=tr.map(t=>t.v[j]);return [cut(x,1/3),cut(x,2/3)];}));
cuts.push([0,1,2].map(j=>{const h=cut(tr.map(t=>Math.abs(t.v[j])),1/3);return [-h,h];}));
cuts.push([cuts[2][1],cuts[2][0],cuts[2][2]], [cuts[2][1],cuts[2][2],cuts[2][0]]);
const u=rng(98112);te.forEach(t=>{t.noise=Array.from({length:3},()=>2*u()-1);});
const rate=tr.filter(s=>s.event).length/tr.length;
const arms={};
for(const [i,name] of ['signe','bande','alternance','tertiles','tiers_sym','largue_2','largue_3'].entries()){
 const key=v=>v.map((x,j)=>x<=cuts[i][j][0]?0:x<=cuts[i][j][1]?1:2).join('');
 const counts={};
 for(const {v,event} of tr){const k=key(v),a=counts[k]??=[0,0];a[+event]++;}
 for(const mode of ['native','converti','bruite']){
 let changed=0;
 let tp=0,tn=0,p=0,n=0;
 for(const {v,event,noise} of te){const vx=mode==='native'?v:v.map((x,j)=>((2*x)+(mode==='bruite'?2*noise[j]:0))/2);const k=key(vx);changed+=+(k!==key(v));const a=counts[k]??[0,0];const y=(a[1]+1)/(a[0]+a[1]+2)>rate;if(event){p++;tp+=+y;}else{n++;tn+=+!y;}}
 if(mode==='converti'&&changed)throw Error('Unit mismatch');
 arms[name+'_'+mode]={changed,p,n,tp,tn,recall:tp/p,precision:tp/(tp+n-tn),ba:(tp/p+tn/n)/2,occupied:Object.keys(counts).length,entropy_normalized:-Object.values(counts).reduce((s,c)=>{const p=(c[0]+c[1])/tr.length;return s+p*Math.log(p);},0)/Math.log(27)};
}}
console.log(JSON.stringify({trainRate:rate,arms},null,2));