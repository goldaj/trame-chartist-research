const vals=[[-1,1],[-1,2],[0,1],[0,2],[1,1],[1,2]];
function perms(p){
 if(!p.length)return [[]];
 return p.flatMap((x,i)=>perms(p.filter((_,k)=>k!==i)).map(q=>[x,...q]));
}
function order(pack){
 let first=new Map();
 for(const [b,q] of pack)if(!first.has(b))first.set(b,q);
 const sum=(f)=>[...first].reduce((s,[b,q])=>s+f(b,q),0);
 return [sum((b,q)=>q),sum((b,q)=>b*q)];
}
let total=0,width=0,signedWidth=0,packetNotFirst=0,example=null;
for(let w=0;w<6**4;w++)for(let m=0;m<8;m++){
 const a=Array.from({length:4},(_,j)=>vals[Math.floor(w/6**j)%6]);
 let P=[[]];
 a.forEach((v,i)=>{if(i&&(m>>(i-1)&1))P.push([]);P.at(-1).push(v);});
 let mins=0,maxs=0,sl=0,sh=0,packet=0;
 for(let b=-1;b<=1;b++){
  const p=P.find(z=>z.some(v=>v[0]===b));if(!p)continue;
  const q=p.filter(x=>x[0]===b).map(x=>x[1]), lo=Math.min(...q), hi=Math.max(...q);
  mins+=lo;maxs+=hi;sl+=Math.min(b*lo,b*hi);sh+=Math.max(b*lo,b*hi);packet+=q.reduce((s,z)=>s+z,0);
 }
 const paths=P.reduce((u,p)=>u.flatMap(l=>perms(p).map(q=>l.concat(q))),[[]]).map(order);
 const v=paths.map(x=>x[0]),z=paths.map(x=>x[1]);
 if(mins!==Math.min(...v)||maxs!==Math.max(...v)||sl!==Math.min(...z)||sh!==Math.max(...z))throw Error("bound");
 total++;width+=+(mins!==maxs);signedWidth+=+(sl!==sh);packetNotFirst+=+(packet>maxs);
 if(mins!==maxs&&packet>maxs)example??={packs:P,lo:mins,hi:maxs,packet};
}
console.log(JSON.stringify({total,width,signedWidth,packetNotFirst,example}));
