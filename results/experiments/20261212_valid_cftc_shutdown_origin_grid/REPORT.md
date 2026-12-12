# VALID · Le faux calendrier CFTC change 67 jours sur 77

[Fenêtre du rattrapage](../20261212_d1_cftc_shutdown_backfill_clock/REPORT.md). L’édition d’observation du 12 février, manquante au premier contrôle, a maintenant été retrouvée dans le [sommaire officiel](https://www.cftc.gov/MarketReports/CommitmentsofTraders/HistoricalViewable/cot021219). Les [formats TFF](https://www.cftc.gov/files/dea/cotarchives/2019/futures/financial_lf021219.htm) et [CME Legacy](https://www.cftc.gov/files/dea/cotarchives/2019/futures/deacmesf021219.htm) confirment tous deux une date imprimée au **26 février 2019**.

Simulation sans données de positions : pour 77 origines quotidiennes du 22 décembre au 8 mars inclus, activer chaque édition au minuit UTC suivant la date de publication retenue, et expirer après sept jours. Comparer à un calendrier fictif où chaque édition arrive le vendredi attendu. **67 origines** reçoivent une édition différente ou inconnue avec le vrai calendrier. Pendant **35 jours** le vrai état est inconnu, alors que le faux calendrier prétend avoir une édition récente. Il ne faut donc pas mesurer l'âge à partir du jour de téléchargement de l'archive ni injecter les chiffres rétrospectifs dans le trou.

Rejeu exact (dates par paires [vendredi du calendrier fictif, date imprimée]) :

```js
const pairs=[["2018-12-21","2018-12-21"],["2018-12-28","2019-02-01"],["2019-01-04","2019-02-05"],["2019-01-11","2019-02-08"],["2019-01-18","2019-02-12"],["2019-01-25","2019-02-15"],["2019-02-01","2019-02-19"],["2019-02-08","2019-02-22"],["2019-02-15","2019-02-26"],["2019-02-22","2019-03-01"],["2019-03-01","2019-03-05"],["2019-03-08","2019-03-08"]];
const d=86400000,t0=Date.parse("2018-12-22"),t1=Date.parse("2019-03-09");
function ix(t,j){
  let i=pairs.findLastIndex(a=>Date.parse(a[j])+d<=t);
  return i>=0&&t-Date.parse(pairs[i][j])-d<7*d?i:-1;
}
let different=0,unknown=0,staleWrong=0;
for(let t=t0;t<t1;t+=d){
  let a=ix(t,0),b=ix(t,1);
  different+=+(a!==b);unknown+=+(b<0);staleWrong+=+(b<0&&a>=0);
}
console.log({n:(t1-t0)/d,different,unknown,staleWrong});
```

Pas de score, de données de prix, de réserve ni d’ordre.
