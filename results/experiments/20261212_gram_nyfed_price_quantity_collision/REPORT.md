# GRAM · Le titre au taux maximal est-il aussi celui qui manque ?

[Premières enchères qualifiées](../20261212_h1_nyfed_securities_lending_probe/REPORT.md). Prototyper, par enchère terminée, la part du nominal rejeté qui appartient aux titres ayant le **taux maximal**. En cas d'égalité, prendre tous les titres concernés, sans dépendre de leur identifiant ou de leur rang dans le fichier. Si rien n'est rejeté, état distinct « non applicable » ; si le taux est manquant sur un titre rationné, garder l’incertitude plutôt qu'un faux zéro.

Deux enchères synthétiques ont le même nominal soumis (25), accepté (20), la même distribution des taux pondérée par les montants acceptés, le même taux maximum (20) et le même nominal rejeté (5). Affecter le taux maximum au titre rationné ou à un autre titre de même montant fait passer le chevauchement de **100 % à 0 %**. L'information est distincte de la moyenne et de la concentration des rejets seules.

```js
function sign(xs){
 const s=xs.reduce((a,[q])=>a+q,0);
 const accepted=xs.reduce((a,[,q])=>a+q,0);
 const amount=xs.reduce((a,[q,w,r])=>a+w*r,0);
 const max=Math.max(...xs.map(([,,r])=>r));
 const total=s-accepted;
 const maxReject=xs.reduce((a,[q,w,r])=>a+(r===max?q-w:0),0);
 return [s,accepted,amount,max,total,maxReject];
}
const a=[[10,5,20],[10,10,5],[5,5,8]];
const b=[[10,5,8],[10,10,5],[5,5,20]];
const q=sign(a),r=sign(b);
if(q.slice(0,5).join()!=r.slice(0,5).join()||q[5]===r[5])throw Error("collision");
if(sign([[10,5,20],[10,10,5],[5,5,20]])[5]!==5)throw Error("tie");
console.log(JSON.stringify({q,r}));
```

Le témoin sans interaction conserve la paire taux maximum et concentration du rejet ; le témoin permuté ne permute que des taux entre titres de même poids, ce qui garde la moyenne et les marges. La collision ne prouve aucun apport pour le BTC. Aucune réserve ni étiquette lue, aucun ordre.
