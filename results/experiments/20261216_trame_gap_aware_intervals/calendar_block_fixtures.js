// Synthetic calendar-block checks. No BTC data.
function blocks(rows,W,anchor=0){
 if(!Number.isInteger(W)||W<=0)throw Error('block width');
 const m=new Map();
 for(let i=0;i<rows.length;i++){
  const z=rows[i];if(!Number.isInteger(z.t)||(i&&z.t<=rows[i-1].t))throw Error('chronology');
  if(![0,1].includes(z.y)||![-1,0,1].includes(z.delta))throw Error('paired outcome');
  const k=Math.floor((z.t-anchor)/W),v=m.get(k)??{n:[0,0],sum:[0,0]};
  v.n[z.y]++;v.sum[z.y]+=z.delta;m.set(k,v);
 }
 return m;
}
function pairedDelta(v){const n=[0,0],s=[0,0];for(const a of v)for(let y=0;y<2;y++){n[y]+=a.n[y];s[y]+=a.sum[y];}return n.every(Boolean)?0.5*(s[0]/n[0]+s[1]/n[1]):null;}
const xs=[{t:0,y:0,delta:1},{t:1,y:0,delta:0},{t:2,y:1,delta:0},{t:700,y:1,delta:-1},{t:701,y:0,delta:0},{t:702,y:0,delta:0}];
const m=blocks(xs,24);
if(JSON.stringify([...m.keys()])!=='[0,29]')throw Error('gap collapsed');
if([...m.values()].some(v=>v.n[0]+v.n[1]!==3))throw Error('wrong blocks');
if(pairedDelta(m.values())!==-0.125)throw Error('wrong paired delta');
if(pairedDelta(blocks(xs.slice(0,2),24).values())!==null)throw Error('undefined replicate not rejected');
let rejected=false;try{blocks([xs[0],xs[0]],24);}catch(_){rejected=true;}if(!rejected)throw Error('duplicate not rejected');
console.log('5 calendar block fixtures passed; no market readings');
