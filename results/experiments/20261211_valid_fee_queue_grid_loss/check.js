const H=[];for(let a=0;a<=4;a++)for(let b=0;b<=4-a;b++)for(let c=0;c<=4-a-b;c++)for(let d=0;d<=4-a-b-c;d++)H.push([a,b,c,d,4-a-b-c-d]);
const T=H.map(h=>[1,2,3,4].map(q=>h.slice(q).reduce((a,b)=>a+b)/4)),full=[0,1,2,3],trim=[1,2];
function flags(a,b,idx){let p=false,n=false;for(const i of idx){p||=T[b][i]>T[a][i];n||=T[b][i]<T[a][i];}return [p&&n,p!==n];}
function route(w,idx,guardIdx=idx){
 let guard=false;
 for(let i=1;i<w.length;i++){if(i>=2&&guard&&flags(w[0],w[i],idx)[0])return i+1;guard||=flags(w[0],w[i],guardIdx)[1];}return 0;
}
function audit(){
 let pair={fullMixed:0,hidden:0,falseMixed:0,promotedGuard:0},series={words:65536,fullClose:0,trimClose:0,blocked:0,spurious:0,trimEarly:0,trimLate:0,trimEarlyFullGuard:0},witness=null;
 for(let a=0;a<H.length;a++)for(let b=0;b<H.length;b++){
  const f=flags(a,b,full),t=flags(a,b,trim);
  pair.fullMixed+=f[0];pair.hidden+=f[0]&&!t[0];pair.falseMixed+=!f[0]&&t[0];pair.promotedGuard+=f[0]&&t[1];
 }
 let seed=93109;
 const pick=()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return Math.floor(seed*H.length/2**32);};
 for(let j=0;j<series.words;j++){
  const w=Array.from({length:4},pick),f=route(w,full),t=route(w,trim),u=route(w,trim,full);
  series.fullClose+=f>0;series.trimClose+=t>0;series.blocked+=f>0&&!t;series.spurious+=t>0&&!f;
  series.trimEarly+=t>0&&f>0&&t<f;series.trimLate+=t>0&&f>0&&t>f;series.trimEarlyFullGuard+=u>0&&(!f||u<f);
  if(!witness&&t>0&&!f)witness=w.map(i=>H[i]);
 }
 if(pair.falseMixed||series.trimEarlyFullGuard||!witness)throw Error('control');
 return {histograms:H.length,orderedPairs:H.length**2,pair,series,witness};
}
console.log(JSON.stringify(audit(),null,2));
