// node fixture.js
function minuteCounts(rows,start,stop,oldCursor,nextCursor){
 if(nextCursor<=oldCursor) throw Error("curseur");
 let last=start;
 const counts=new Map();
 for(const t of rows){
   if(t<start||t>=stop||t<last) throw Error("ordre ou borne");
   const key=Math.floor(t/60)*60;
   counts.set(key,(counts.get(key)??0)+1);
   last=t;
 }
 return [...counts];
}
const eq=(a,b)=>{if(JSON.stringify(a)!==JSON.stringify(b))throw Error("résultat");};
eq(minuteCounts([0,10,10,120,179],0,180,4,5),[[0,3],[120,2]]);
eq(minuteCounts([],0,180,4,5),[]);
for(const [x,a,b,cur] of [[[180],0,180,5],[[-1],0,180,5],[[3,2],0,180,5],[[1],0,180,4]]){
 let caught=false;
 try{minuteCounts(x,a,b,4,cur);}catch{caught=true;}
 if(!caught)throw Error("entrée invalide reçue");
}
console.log("6 contrôles synthétiques réussis");