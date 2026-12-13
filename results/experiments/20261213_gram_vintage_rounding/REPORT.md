# GRAM — L’arrondi ne doit pas compter deux fois la valeur partagée

Sur **125** triples où chaque valeur est arrondie à l’unité, le signe de la différence totale peut être certifié **60** fois. Traiter indépendamment les deux intervalles de mouvement et de révision n’en certifie que **30**. La valeur centrale commune s’annule dans la différence totale ; sommer ses marges deux fois perd de l’information. **28** triples certifient en revanche une opposition entre les deux voix, ce qui n’implique pas que la résultante ait un signe certifié. Contrôles de bornes exactes aux sommets et d’inversion passés.

Pour un token à millésimes : conserver les voix individuellement comme positives/négatives/indéterminées, mesurer leur opposition, puis calculer séparément le signe total à partir des deux extrémités. Utiliser la précision de la source, jamais une valeur forcée à zéro. Cette fixture complète [le modèle à deux voix](../20261213_gram_vintage_duet/REPORT.md), sans résultat de marché.

[Protocole avant énumération](PROTOCOL.md), version `fb26c5fcc514ad1bb8b99387112a6ec9372e10e5`.

```js
const vals=[-2,-1,0,1,2], ends=[-.5,.5], sign=(a,b)=>a>0?1:b<0?-1:0;
let precise=0,loose=0,recovered=0,opposition=0;
for(const x of vals)for(const y of vals)for(const z of vals){
 const A=y-x,B=z-y,delta=z-x;
 const d=sign(delta-1,delta+1), l=sign(A+B-2,A+B+2);
 if(d)precise++;if(l)loose++;if(d&&!l)recovered++;
 if(sign(A-1,A+1)*sign(B-1,B+1)<0)opposition++;
 let net=[];
 for(const a of ends)for(const b of ends)for(const c of ends)net.push((y+b-x-a)+(z+c-y-b));
 if(Math.min(...net)!==delta-1||Math.max(...net)!==delta+1||d!==-sign(-delta-1,-delta+1))throw Error("uncertainty");
}
console.log({precise,loose,recovered,opposition});
```