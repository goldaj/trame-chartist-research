# GRAM · Quand les lots et l’exposition racontent des histoires inverses

Dans le [contrôle CME](../20261212_d1_cme_micro_contract_unit/REPORT.md), standard et micro ont un ratio de taille 50:1. Posons a et b les variations de lots standard et micro. Les signes de a+b et de 50a+b sont strictement opposés **si et seulement si** a et b sont opposés et |a| < |b| < 50|a|. Aux deux frontières une somme est nulle : conserver ce symbole, ne pas l'attribuer à un conflit strict. Le changement de contrats peut inverser la direction brute sans montrer le moindre changement du signe de l’exposition.

```js
let n=0, flips=0, ties=0;
for(let a=-10;a<=10;a++)for(let b=-501;b<=501;b++){
  const p=Math.sign(a+b),q=Math.sign(50*a+b);
  const x=a*b<0&&Math.abs(a)<Math.abs(b)&&Math.abs(b)<50*Math.abs(a);
  if((p*q<0)!==x)throw Error();
  n++;flips+=x;ties+=+(p*q===0);
}
console.log({n,flips,ties});
```

21 063 cas entiers contrôlés, 5 370 conflits et 41 cas où au moins une somme est nulle. Ce ne sont pas des fréquences de marché. Un parseur peut mémoriser deux voix et ouvrir un fragment sur ce conflit, sans inventer des micros avant listing ; fermer au prochain bulletin transmis non conflictuel et ne jamais compter chaque heure d'une même édition comme preuve. Attention : le témoin pertinent doit connaître a et b, puisque l'algèbre suffit à reproduire le symbole. Ce qui resterait à tester est l’ordre des transitions, sur éditions datées. Aucun score BTC, aucune réserve et aucun nouvel identifiant de grammaire canonique.
