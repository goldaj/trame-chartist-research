// Diagnostic analytique ; aucun modèle, aucun label individuel.
function run(data){
 const pass=(c,n,r,d)=>5*((c[0]+r[0]-d[0])*n[1]+(c[1]+r[1]-d[1])*n[0])>=6*n[0]*n[1];
 const ba=(c,n,r=[0,0],d=[0,0])=>50*((c[0]+r[0]-d[0])/n[0]+(c[1]+r[1]-d[1])/n[1]);
 const frontier=(c,n,m,q,d)=>{let best=null;for(let i=0;i<=q[0];i++)for(let j=0;j<=q[1];j++){if(best&&i+j>=best.total)continue;if(pass(c,n,[m[0]+i,m[1]+j],d))best={total:i+j,minority:[i,j]};}return best;};
 if(frontier([5,5],[10,10],[1,1],[4,4],[0,0]).total!==0)throw Error("exact boundary");
 if(frontier([5,5],[10,10],[1,1],[4,4],[1,1]).total!==2)throw Error("two repairs");
 if(frontier([5,5],[10,10],[1,1],[0,1],[1,1])!==null)throw Error("impossible");
 return data.windows.map(w=>{const a=w.capacity,n=a.map(x=>x.n),c=a.map(x=>x.lastCorrect),m=a.map(x=>x.majorityRepair+x.tieRepair),q=a.map(x=>x.minorityRepair),e=a.map(x=>x.possibleDamage);let maxDamage=-1;for(let i=0;i<=e[0];i++)for(let j=0;j<=e[1];j++)if(pass(c,n,m,[i,j]))maxDamage=Math.max(maxDamage,i+j);
 return {lo:w.lo,hi:w.hi,n,c,m,q,e,baseline:ba(c,n),ceiling:ba(c,n,m),maxDamage,scenarios:[0,1,5,10,20].map(p=>{const d=e.map(v=>Math.ceil(v*p/100));return {p,d,minimum:frontier(c,n,m,q,d)}}),observed:a[0].selectors.map(s=>{const t=a[1].selectors.find(x=>x.name===s.name),r=[s.R,t.R],d=[s.D,t.D];return {name:s.name,r,d,actualMinority:s.minorityRepair+t.minorityRepair,ba:ba(c,n,r,d),minimum:frontier(c,n,m,q,d)}})};});
}
if(typeof module!=="undefined"&&require.main===module)console.log(JSON.stringify(run(JSON.parse(require("fs").readFileSync(process.argv[2],"utf8"))),null,2));
