# GRAM — Séparer la révision du mouvement dans chaque édition macro

Sur 125 triples synthétiques autour du passage d’un millésime au suivant : **60 conflits** de signe entre révision de la dernière donnée et mouvement à édition constante. Comparer simplement les deux derniers chiffres **inverse le mouvement dans 20 cas** et le **masque dans 20 autres**. Ces proportions ne sont pas des taux historiques. Les gardes avant disponibilité et après ajout d’une édition future passent. Une édition avec la même date d’observation est une révision seule ; le champ mouvement est inconnu, non égal à zéro.

**Utilisation prévue** : token de nouveauté par édition, voix « révision » et voix « nouvelle observation », drapeau de conflit, âge courant dans un canal distinct. Sous publications NFCI rapprochables ou archive ADS, le plus petit test doit comparer différence naïve, les deux voix séparées et l’âge seul. Préférer un témoin au même nombre d’éditions, pas 168 copies d’un mot hebdomadaire. En cas de chevauchement absent des deux millésimes, ni interpolation ni révision déduite. Pas de score ni lecture de réserve.

[Protocole avant énumération](PROTOCOL.md), version `be6976bc99a4c89080d38bab1dcf4416d3009ec9`.

```js
const step=(old,cur,t)=>{
 if(cur.available>t)return null;
 if(!cur.values.has(old.last))return {status:"unknown"};
 const x=old.values.get(old.last), y=cur.values.get(old.last), z=cur.values.get(cur.last);
 if(![x,y,z].every(Number.isFinite)||cur.last<old.last)throw Error('invalid vintage');
 const revision=y-x, motion=cur.last===old.last?null:z-y, naive=z-x;
 if(naive!==revision+(motion??0))throw Error('identity');
 return {status:motion===null?"revision_only":"transition",revision,motion,naive};
};
const v=(available,last,series)=>({available,last,values:new Map(series)});
let opp=0,flip=0,erase=0,all=0;
for(let x=-2;x<=2;x++)for(let y=-2;y<=2;y++)for(let z=-2;z<=2;z++){
 const p=v(0,0,[[0,x]]), q=v(12,1,[[0,y],[1,z]]);
 if(step(p,q,11)!==null)throw Error("early");
 const a=step(p,q,12), k=JSON.stringify(a);
 if(a.revision*a.motion<0)opp++;
 if(a.naive*a.motion<0)flip++;
 if(a.naive===0&&a.motion!==0)erase++;
 const future=v(20,1,[[0,99],[1,99]]);
 if(step(q,future,12)!==null||JSON.stringify(step(p,q,12))!==k)throw Error("leak");
 all++;
}
const out=step(v(0,0,[[0,1]]),v(1,0,[[0,2]]),1);
if(out.status!=="revision_only"||out.motion!==null||out.revision!==1)throw Error("same point");
if(step(v(0,0,[[0,1]]),v(1,1,[[1,2]]),1).status!=="unknown")throw Error("gap");
console.log(JSON.stringify({all,opp,flip,erase}));
```
