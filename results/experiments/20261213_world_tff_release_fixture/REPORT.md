# WORLD — Sept éditions CFTC réutilisables comme test de jointure

Les sept [pieds de rapports CFTC TFF futures seuls](editions.json) donnent les dates d’édition, pas l’heure de réception. Toutes les lignes de la fixture entrent au **lendemain à minuit UTC**, jamais à la date des positions. Retards observation → origine admissible : **4 jours pour 6/7**, **7 jours** pour les positions du 15 juin 2021 (publication décalée). Le pied de page daté **21 juin** confirme l’[annonce de calendrier](../20261213_world_cot_juneteenth_quarantine/REPORT.md). Les pieds de mai donnent désormais les dates **21 et 28 mai**, auparavant inférées par cadence.

Ce fichier est un **jeu de test délibérément discontinu**, pas un historique pour entraîner. Test d’expiration d’une ligne à sept jours : ne pas propager un état de juin jusqu’à novembre. La durée de sept jours n’est ni une inférence économique ni un paramètre sélectionné. Les sept tests de frontière et le test d’exception de juin passent. Pour rejouer dans Node, enregistrer le code ci-dessous dans le même répertoire que `editions.json` et ajouter `console.log(check(require("./editions.json").rows))`.

```js
const DAY=86400000;
function admissible(rows,t,ttl=7){
 const ms=Date.parse(t);if(!Number.isFinite(ms))throw Error("bad origin");
 return rows.filter(r=>Date.parse(r.earliest_utc)<=ms&&ms-Date.parse(r.earliest_utc)<ttl*DAY).at(-1)?.observed??null;
}
function check(rows){
 for(let i=0;i<rows.length;i++){
   const r=rows[i], ms=Date.parse(r.earliest_utc);
   if(ms!==Date.parse(r.edition)+DAY||!(Date.parse(r.observed)<Date.parse(r.edition)))throw Error("bad metadata");
   if(i&&Date.parse(rows[i-1].earliest_utc)>=ms)throw Error("not sorted");
   if(admissible(rows,new Date(ms-1).toISOString())===r.observed)throw Error("premature");
   if(admissible(rows,r.earliest_utc)!==r.observed)throw Error("missing at availability");
 }
 if(admissible(rows,"2021-06-19T00:00:00Z")!==null||
    admissible(rows,"2021-06-22T00:00:00Z")!=="2021-06-15"||
    admissible(rows,"2021-06-26T00:00:00Z")!=="2021-06-22"||
    admissible(rows,"2021-07-03T00:00:00Z")!==null)throw Error("gap or holiday");
 return rows.length;
}
```

Aucun prix, modèle ni ouverture de réserve. Le prochain lot de sources doit vérifier les éditions contiguës, notamment celles absentes entre les deux blocs de mai et de juin, avant de lancer un fit.