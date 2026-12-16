const spec={
  "hypothesis": "Factorizing path-order and dimensionless amplitude beats either component across heterogeneous planted rules, but only where missing component is useful; no market claim.",
  "seed": 1712161849,
  "nTrain": 4096,
  "nMonitor": 8192,
  "conditions": [
    "order",
    "amplitude",
    "xor",
    "null"
  ],
  "amplitudeThreshold": "median of absolute final log displacement TRAIN only",
  "controls": [
    "majority",
    "order",
    "amplitude",
    "joint",
    "joint with 90% amplitude magnification at MONITOR and frozen thresholds",
    "joint with train-median recalibration from unlabeled shifted TRAIN copies"
  ],
  "metric": "balanced accuracy with no abstention",
  "signalNoise": 0.2,
  "pre2022": "no market data"
};
let s=spec.seed;function u(){s^=s<<13;s^=s>>>17;s^=s<<5;return (s>>>0)/4294967296}
const records=n=>Array.from({length:n},()=>{const order=+(u()<.5),mag=.25+.75*u(),x=mag*(u()<.5?-1:1),j=.03+.05*u(),v=[0,...(order?[-(1+j),1+j]:[1+j,-(1+j)]),x];return {v,x,order:+(v.indexOf(Math.min(...v))<v.indexOf(Math.max(...v))),mag,noise:u(),coin:+(u()<.5)}});
const training=records(spec.nTrain),monitor=records(spec.nMonitor);const sorted=training.map(f=>Math.abs(f.x)).sort((a,b)=>a-b),mid=(sorted[2047]+sorted[2048])/2;
const truth=(f,which)=>{const a=+(f.mag>=.625),raw={order:f.order,amplitude:a,xor:f.order^a,null:f.coin}[which];return raw^(which!=="null"&&f.noise<spec.signalNoise)};
function key(f,which,scale,threshold){const a=+(Math.abs(f.x*scale)>=threshold); return ({majority:0,order:f.order,amplitude:a,joint:2*f.order+a})[which]}
const res={mid,scenarios:{}};for(const which of spec.conditions){const out=res.scenarios[which]={};for(const kind of spec.controls){const model=kind.split(" ")[0],train=Array.from({length:4},()=>[0,0]);for(const f of training)train[key(f,model,1,mid)][truth(f,which)]++;
const k=kind.includes("recalibration")?1.9:1;
const scale=kind.includes("magnification")||kind.includes("recalibration")?1.9:1;
const correct=[0,0],total=[0,0];for(const f of monitor){const tab=train[key(f,model,scale,mid*k)],y=truth(f,which);total[y]++;correct[y]+=+(+(tab[1]>tab[0])===y);}
out[kind]=Number((50*(correct[0]/total[0]+correct[1]/total[1])).toFixed(3));}}
console.log(JSON.stringify(res,null,2));