# GRAM · Une nouvelle publication n’est pas toujours une nouvelle mesure

[Manifestes CFTC du rattrapage](../20261212_d1_cftc_shutdown_backfill_clock/REPORT.md) et [dernière édition vérifiée](../20261212_valid_cftc_shutdown_origin_grid/REPORT.md). Prototyper un token à deux horloges : l’âge de la mesure lors de son activation et l’intervalle entre deux publications. Une mesure de plus de sept jours qui est publiée moins de sept jours après la précédente est un état de rattrapage ; à âge égal avec un intervalle plus long, c’est une reprise ou un retard isolé. Sans publication, ne pas inventer d'émission.

Sur la fenêtre déc. 2018–mars 2019, première reprise : mesure âgée de **40 jours**, nouvelle édition après **42 jours** sans publication. Puis **neuf** publications de rattrapage en intervalles de trois ou quatre jours, avec des âges de **37 à 8 jours**. Enfin l'édition du 8 mars revient à 4 jours d'âge de la mesure. L'intervalle de trois jours existe donc à la fois en rattrapage et dans le retour à l’état frais : un témoin qui observe seulement la cadence ne les distingue pas.

Rejeu exact au minuit UTC d'après publication :

```js
const rows=[["2018-12-18","2018-12-21"],["2018-12-24","2019-02-01"],["2018-12-31","2019-02-05"],["2019-01-08","2019-02-08"],["2019-01-15","2019-02-12"],["2019-01-22","2019-02-15"],["2019-01-29","2019-02-19"],["2019-02-05","2019-02-22"],["2019-02-12","2019-02-26"],["2019-02-19","2019-03-01"],["2019-02-26","2019-03-05"],["2019-03-05","2019-03-08"]];
const d=86400000,t0=s=>Date.parse(s)/d;
console.log(rows.map(([t,p],i)=>{
 const observationAge=t0(p)+1-t0(t);
 const releaseGap=i?t0(p)-t0(rows[i-1][1]):null;
 const state=observationAge<=7?"fresh":releaseGap!==null&&releaseGap<7?"catchup":"slow";
 return {observationAge,releaseGap,state};
}));
```

Pure structure, aucune lecture de position, aucun score ni ordre, réserve intacte. Tester sur une période assez riche avant de supposer un avantage contre horloge seule ; la seule suspension 2018–19 ne justifie pas un fit.
