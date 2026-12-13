const train={}, actual=[{},{}], fixed={'8,0':1};
const H=16, size=1<<H;
function add(o,k,v){o[k]=(o[k]||0)+v;}
for(let w=0;w<size;w++){
 const a=Array.from({length:H},(_,i)=>(w>>i)&1);
 const repeats=a.slice(1).filter((x,i)=>x===a[i]).length;
 const weights=[1/size,.5*.75**repeats*.25**(15-repeats)];
 const seen=new Set();let t=0,k=2,n=0;
 while(t+k<=H){
  t+=k;n++;
  const pair=2*a[t-2]+a[t-1],long=Number(!seen.has(pair));seen.add(pair);
  const key=t+','+k, z=train[key]||[0,0];z[long]++;train[key]=z;
  k=long?4:2;
 }
 weights.forEach((v,j)=>add(actual[j],n+','+(H-t),v));
}
const synth={};
function move(t,k,n,w) {
 if(w===0)return;
 if(t+k>H){add(synth,n+','+(H-t),w);return;}
 const z=train[(t+k)+','+k];
 if(!z)throw Error('unsupported witness state');
 const p=z[1]/(z[0]+z[1]);
 move(t+k,2,n+1,w*(1-p));move(t+k,4,n+1,w*p);
}
move(0,2,0,1);
function stats(o){
 const s=[0,0,0];
 for(const [k,v] of Object.entries(o)){const [n,a]=k.split(',').map(Number);s[0]+=v;s[1]+=v*n;s[2]+=v*Number(a>0);}
 if(Math.abs(s[0]-1)>1e-10)throw Error('normalization');return s;
}
function tv(x,y){return [...new Set([...Object.keys(x),...Object.keys(y)])].reduce((a,k)=>a+Math.abs((x[k]||0)-(y[k]||0)),0)/2;}
console.log(JSON.stringify({actual:actual.map(stats),synth:stats(synth),tv:actual.map(o=>[tv(o,synth),tv(o,fixed)]),states:Object.keys(train).length}));