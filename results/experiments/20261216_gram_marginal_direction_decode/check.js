const tuples=[];
for(let i=0;i<=10;i++)for(let j=0;j<=10-i;j++)tuples.push([i,j,10-i-j]);
let results={};
for(const up of [45,55,65]){
 const down=100-up;
 let reverse=0,tie=0,agree=0;
 for(const a of tuples)for(const b of tuples){
   const pa=a.map(x=>up*x),pb=b.map(x=>down*x);
   const sum=u=>u.reduce((x,y)=>x+y,0);
   if(sum(pa)!==10*up||sum(pb)!==10*down)throw Error("broken marginal");
   const m=up>down;
   const joint=Math.max(...pa)-Math.max(...pb);
   if(joint===0)tie++;
   else if((joint>0)!==m)reverse++;
   else agree++;
 }
 results[up]={pairs:tuples.length**2,reverse,tie,agree};
}
const up=0.55, down=0.45;
const posterior=[1,1,1];const jointBefore=Math.max(...posterior)*down/3;
posterior[2]++;
const jointAfter=Math.max(...posterior)*down/4,maxRise=up/3;
if(!(jointBefore<maxRise&&maxRise<jointAfter))throw Error("fixture fails");
console.log(JSON.stringify({results,fixture:{upMarginal:up,downMarginal:down,beforeStrongDown:jointBefore,afterStrongDown:jointAfter,maxRise}},null,2));
