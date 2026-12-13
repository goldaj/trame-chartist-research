# GRAM — Distinguer l’ordre des signes du rythme d’activité

Sur **18 480** mots, déplacer les six zéros ne change **jamais** le nombre, le signe, le résidu ou le rang actif des coupures pour une même suite de six mouvements. En revanche, la lecture physique produit **337** signatures à l’intérieur des **9** états d’horloge active. Une seule suite de mouvements peut donner jusqu’à **84** signatures physiques selon les pauses. Dans 7 392 cas (40 %), aucun parseur ne ferme : les horloges ne peuvent alors rien distinguer par l’instant d’une coupure.

C’est un témoin pour [le test H+1](../20261213_h1_nested_punctuation_replay/REPORT.md), pas un nouveau résultat BTC. Le nombre de signes non nuls ne doit pas être annoncé comme nombre de transactions ; un corps plat négocié est nul pour cette grammaire aussi. Avant un nouveau fit, comparer (a) temps physique, (b) temps actif, (c) rythme des pauses sans coups directionnels, à mêmes fenêtres et fractions de zéros. Garder les minutes manquantes hors du témoin : leur zéro ne serait pas attesté.

[Protocole avant énumération](PROTOCOL.md), version `813f2a8ac4a56fd4093db3cd7bd15eadce5605fd`.

```js
const pop=m=>m.toString(2).replaceAll('0','').length;
function parse(w){
  return [2,3].map(k=>{
    let r=0, active=0, wall=[], event=[];
    for(const [i,s] of w.entries()){
      active+=!!s; r+=s;
      if(Math.abs(r)===k){ wall.push([i+1,Math.sign(r)]);event.push([active,Math.sign(r)]);r=0;}
    }
    return {wall,event,r};
  })
}
const J=JSON.stringify, bins=new Map(), uniform=[];
let cases=0, silent=0;
for(let word=0;word<64;word++){
 if(pop(word)!==3)continue;
 const letters=Array.from({length:6},(_,i)=>(word>>i)&1?1:-1);
 const ideal=parse(letters).map(m=>[m.event,m.r]);
 const key=J(ideal), b=bins.get(key)||new Set();const isolated=new Set();
 for(let supp=0;supp<4096;supp++){
   if(pop(supp)!==6)continue;
   let j=0;const g=parse(Array.from({length:12},(_,i)=>(supp>>i)&1?letters[j++]:0));
   if(J(g.map(m=>[m.event,m.r]))!==key)throw Error('clock invariant');
   const phys=J(g.map(m=>[m.wall,m.r]));b.add(phys);isolated.add(phys);cases++;
   if(!g.some(m=>m.wall.length))silent++;
 }
 bins.set(key,b);uniform.push(isolated.size);
}
console.log(JSON.stringify({cases,silent,physicalStates:[...bins.values()].reduce((s,c)=>s+c.size,0),activeStates:bins.size,perWordMin:Math.min(...uniform),perWordMax:Math.max(...uniform)}));
```
