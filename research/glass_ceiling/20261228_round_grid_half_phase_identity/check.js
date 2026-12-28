function run(){
 const A=(x,m)=>{if(!x)throw Error(m)}
 const f=(x,g,phase)=>Math.floor((2*x-phase*g)/(2*g));
 function actual(a,b,g){return [+(f(a,g,0)!==f(b,g,0)),+(f(a,g,1)!==f(b,g,1))]}
 function canonical(a,b,g){let u=Math.floor(2*Math.min(a,b)/g),v=Math.floor(2*Math.max(a,b)/g),d=v-u;if(d===0)return[0,0];if(d>=2)return[1,1];return u%2===0?[0,1]:[1,0]}
 let count=0,dist=[0,0,0],pairs=[0,0,0,0],examples={}
 for(let g=1;g<=16;g++)for(let a=-32;a<=32;a++)for(let b=-32;b<=32;b++){
  let p=actual(a,b,g),q=canonical(a,b,g);A(p.join()===q.join(),"identity")
  let d=Math.min(2,Math.abs(Math.floor(2*a/g)-Math.floor(2*b/g)));dist[d]++;pairs[2*p[0]+p[1]]++;count++;
 }
 let bars=0,ctGap=0,normal=0,normalDifferent=0,gapBars=0;
 for(let g=2;g<=8;g++)for(let lo=0;lo<=12;lo++)for(let hi=lo;hi<=12;hi++)for(let c=lo;c<=hi;c++)for(let prev=0;prev<=12;prev++){
  let x=actual(prev,c,g),y=actual(lo,hi,g),inside=prev>=lo&&prev<=hi
  for(let j=0;j<2;j++){if(x[j]&&!y[j]){A(!inside,"cross without range implies gap");ctGap++;examples[j]??={g,lo,hi,c,prev}}}
  if(inside){normal++;normalDifferent+=x[0]!==y[0]||x[1]!==y[1]}else gapBars++;bars++;
 }
 return{count,dist,pairs,bars,normal,normalDifferent,gapBars,ctGap,examples}
}
if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(run(),null,2));