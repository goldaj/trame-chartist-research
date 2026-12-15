// Run with Node.js. Complete factorial fixture, no market data.
const paths=[[]];let deck=paths;
for(let i=0;i<4;i++)deck=deck.flatMap(p=>[-1,0,1].map(x=>[...p,x]));
function passage(p,k){
 let level=0;
 for(let i=0;i<4;i++){
  level+=p[i];
  if(Math.abs(level)>=k)return Math.sign(level);
 }
 return 0;
}
const threshold=deck.map(p=>p.filter(Boolean).length>=3?3:1);
const result={};
for(const name of ["fixed1","fixed2","fixed3","adaptive","rotated"]){
 const c={n:0,negative:0,expiration:0,positive:0,nonzeroClose:0,
          nonzeroCloseCovered:0,sameSignCovered:0,trueFlatTaggedExpiration:0,wide:0};
 for(let i=0;i<deck.length;i++){
  const k=name==="adaptive"?threshold[i]:name==="rotated"?threshold[(i+1)%deck.length]:+name.at(-1);
  for(const p of deck){
   const y=passage(p,k),d=Math.sign(p.reduce((a,x)=>a+x,0));
   c.n++;c.wide+=Number(k===3);
   c[["negative","expiration","positive"][1+y]]++;
   c.nonzeroClose+=Number(d!==0);
   c.nonzeroCloseCovered+=Number(d!==0&&y!==0);
   c.sameSignCovered+=Number(d!==0&&y===d);
   c.trueFlatTaggedExpiration+=Number(d===0&&y===0);
  }
 }
 if(c.n!==6561||c.positive!==c.negative||c.negative+c.expiration+c.positive!==c.n)throw Error('fixture');
 result[name]={...c,alwaysExpirationTop1:c.expiration/c.n,
   alwaysExpirationClassBalanced:1/3,directionCoverage:c.nonzeroCloseCovered/c.nonzeroClose,
   retrospectiveDirectionConditional:c.sameSignCovered/c.nonzeroCloseCovered};
}
if(JSON.stringify(result.adaptive)!==JSON.stringify(result.rotated))throw Error('budget match');
console.log(JSON.stringify(result,null,2));
