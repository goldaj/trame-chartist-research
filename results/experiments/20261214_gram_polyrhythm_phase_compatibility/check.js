function gcd(a,b){while(b)[a,b]=[b,a%b];return a}
const mod=(a,n)=>((a%n)+n)%n;
const compatible=(p,q,a,b)=>mod(a-b,gcd(p,q))===0;
function parse(stream){
 let h=[[],[]],out=[];
 for(let i=0;i<stream.length;i++){
  const s=stream[i];if(s===null){h=[[],[]];continue;}
  for(let j=0;j<2;j++)if(s[j]){h[j].push(i);if(h[j].length>3)h[j].shift();}
  if(h.some(x=>x.length<3))continue;
  const [p,q]=h.map(a=>a[2]-a[1]);
  if(p!==h[0][1]-h[0][0]||q!==h[1][1]-h[1][0])continue;
  const ok=compatible(p,q,h[0][2],h[1][2]);
  const fit=3*Math.min(p,q)===2*Math.max(p,q);
  if(s[0]&&s[1]&&!ok)throw Error('contradiction');
  if(fit&&s[0]&&s[1])out.push({i,p,q});
 }
 return out;
}
const eq=(a,b)=>JSON.stringify(a)===JSON.stringify(b);let cases=0,ratios=0,incompat=0,pre=0;
for(let p=2;p<=12;p++)for(let q=2;q<=12;q++)for(let a=0;a<p;a++)for(let b=0;b<q;b++){
 const period=p*q/gcd(p,q),s=Array.from({length:period+3*Math.max(p,q)},(_,i)=>[i%p===a,i%q===b]);
 const brute=s.slice(0,period).some(x=>x[0]&&x[1]),good=compatible(p,q,a,b);
 if(brute!==good||good!==compatible(p,q,a+17,b+17))throw Error('CRT');cases++;
 if(3*Math.min(p,q)!==2*Math.max(p,q))continue;
 ratios++;if(!good)incompat++;
 const v=parse(s);
 if(good!==!!v.length)throw Error('certificat');
 for(let i=0;i<=s.length;i++){if(!eq(parse(s.slice(0,i)),v.filter(x=>x.i<i)))throw Error('prefix');pre++;}
 const r=parse([...s,null,...s]);if(!eq(r.slice(v.length).map(x=>({...x,i:x.i-s.length-1})),v))throw Error('reset');
}
console.log(JSON.stringify({cases,ratios,incompat,pre,witness:[compatible(6,4,0,0),compatible(6,4,0,1)]}));

