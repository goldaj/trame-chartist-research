# GRAM — Les pauses ont une association au signe, distincte de leur longueur

Sur **1 280** mots synthétiques, renverser l’ordre des pauses closes change **576** mesures (45 %), dont **288** inversions franches du signe (22,5 %), sans toucher à la suite directionnelle ni à la distribution des durées. Les 80 cas où toutes les pauses closes sont identiques restent invariants. L'inversion de tous les signes inverse exactement la mesure ; changer la durée ouverte n’a aucun effet.

**Candidat pour un vrai test :** conserver une fenêtre d’observation fixe et normaliser l’écart de somme par le total des pauses déjà closes ; utiliser durée ouverte, zéros totaux et série de signes comme témoins séparés. Le retournement des durées est un placebo calculé seulement sur la fenêtre close, pas une grammaire qui aurait réécrit le passé ni une permutation indépendante. Vérifier si l’association améliore la prévision par rapport à ce placebo au lieu de choisir la meilleure de nombreuses rotations. Aucune valeur BTC, aucun ajustement.

[Protocole avant énumération](PROTOCOL.md), version `5b0a380759f4cad618e84dcc2bbd6bb91fc7ee4b`.

```js
const pop=m=>m.toString(2).replaceAll('0','').length;
let n=0,changed=0,opposed=0,outs=new Set(),fixed=0;
function metric(s,p){return p.slice(0,-1).reduce((a,v,i)=>a+s[i]*v,0)}
for(let w=0;w<64;w++){
 if(pop(w)!==3)continue;
 const s=Array.from({length:6},(_,i)=>(w>>i)&1?1:-1);
 for(let m=0;m<64;m++){
  const p=Array.from({length:6},(_,i)=>(m>>i)&1);
  const x=metric(s,p), q=p.slice(0,-1).reverse().concat(p.at(-1)), y=metric(s,q);
  if(metric(s.map(v=>-v),p)!==-x||metric(s,p.slice(0,-1).concat(1-p.at(-1)))!==x)throw Error('wrong');
  if(new Set(p.slice(0,-1)).size===1){if(x!==y)throw Error('constant');fixed++}
  n++;if(x!==y)changed++;if(x*y<0)opposed++;outs.add(x);
 }
}
console.log(JSON.stringify({n,changed,opposed,unique:[...outs].sort((a,b)=>a-b),constant_cases:fixed}));
```
