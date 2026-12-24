# BEA : l'horloge d'un bulletin ne suffit pas pour un token composite

[Protocole avant test](PROTOCOL.md), gelé à `6249492afb4b2eccea4dbca9ade4c99efe461f7b`. **13 assertions passent**, deux exécutions identiques sur les trois communiqués 2019. Le revenu et la consommation réelle d'un mois n'arrivent pas ensemble pendant ce rattrapage administratif.

| Jointure naïve | Origines horaires prématurées | Origines journalières prématurées |
|---|---:|---:|
| PCE réel janvier au moment où le revenu janvier arrive | 671 | 28 |
| PCE réel février au moment où le revenu février arrive | 744 | 31 |
| Révision d'avril de janvier substituée à première version de mars | 744 | 31 |

Le 1er mars, janvier PCE réel indisponible. Le 29 mars, janvier +0,1 %, février PCE réel indisponible. Le 29 avril, janvier +0,4 % révisé, février 0,0 % arrondi avec signe négatif documenté, mars +0,7 %. Février et mars appartiennent à un même événement. Les origines sont des positions de grille, pas des observations indépendantes ni des prévisions. L'embargo est un **plancher** documentaire, pas une preuve de l'instant de réception ; aucun ajout au modèle, aucun score ou réserve ouverte.

Correction de référence : le PDF officiel du 1er mars porte bien le numéro BEA 19-06. Les liens sources et valeurs figurent au protocole.

## Reproduction

Copier le code dans un fichier JavaScript et ajouter `console.log(JSON.stringify(run()))`. Exécution dans un isolate JS, bibliothèque standard, aucun réseau. Les valeurs sont des extraits factuels publics, pas un corpus de marché. 

```js
function run(){
const d=Date.parse, H=3600000, D=24*H;
const point=(value,kind="rounded_nonzero",sign=Math.sign(value))=>({value,kind,sign});
const missing={value:null,kind:"unavailable",sign:null};
const events=[
 {issue:"19-06",time:d("2019-03-01T13:30:00Z"),fields:{"income/2019-01":point(-.1),"pce/2019-01":missing}},
 {issue:"19-13",time:d("2019-03-29T12:30:00Z"),fields:{"pce/2019-01":point(.1),"income/2019-02":point(.2),"pce/2019-02":missing}},
 {issue:"19-18",time:d("2019-04-29T12:30:00Z"),fields:{"pce/2019-01":point(.4),"pce/2019-02":point(0,"rounded_zero",-1),"pce/2019-03":point(.7)}}];
function asOf(t){
 let x={};for(const e of events) if(e.time<t)for(const[k,v]of Object.entries(e.fields))x[k]={...v,issue:e.issue};
 return x;
}
function next(t,step){return (Math.floor(t/step)+1)*step}
function n(a,b,step){let count=0;for(let t=next(a,step);t<next(b,step);t+=step)count++;return count;}
const a=events.map(e=>asOf(next(e.time,H)));let asserts=0;
function check(v,label){if(!v)throw Error(label);asserts++;}
const p1="pce/2019-01",p2="pce/2019-02",p3="pce/2019-03";
check(a[0][p1].kind==="unavailable"&&a[0][p1].value===null&&a[0][p1].issue==="19-06","Jan missing");
check(!a[0][p2]&&!a[0][p3],"future months absent");
check(a[1][p1].value===.1&&a[1][p1].issue==="19-13","Jan first");
check(a[1][p2].kind==="unavailable"&&a[1][p2].value===null&&a[1][p2].issue==="19-13"&&!a[1][p3],"Feb missing");
check(a[2][p1].value===.4&&a[2][p1].issue==="19-18","Jan revision");
check(a[2][p2].value===0&&a[2][p2].kind==="rounded_zero"&&a[2][p2].sign===-1&&a[2][p2].issue==="19-18","Feb rounded negative");
check(a[2][p3].value===.7&&a[2][p3].issue===a[2][p2].issue,"Mar same issue");
check(point(0,"exact_zero").kind!==a[2][p2].kind&&a[1][p2].kind!==a[2][p2].kind,"zero vs rounded vs absent");
for(const e of events)check(JSON.stringify(asOf(e.time-1))===JSON.stringify(asOf(e.time)),"strict before "+e.issue);
const orig=[[0,1],[1,2]].map(([i,j])=>({hourly:n(events[i].time,events[j].time,H),daily:n(events[i].time,events[j].time,D)}));
check(orig[0].hourly===671&&orig[0].daily===28,"Jan grid");
check(orig[1].hourly===744&&orig[1].daily===31,"Feb revision grid");
return {assertions:asserts,issues:events.length,jan_pce_anticipation:orig[0],feb_pce_anticipation:orig[1],jan_revision_anticipation:orig[1]};
}
```

Résultat : `{"assertions":13,"issues":3,"jan_pce_anticipation":{"hourly":671,"daily":28},"feb_pce_anticipation":{"hourly":744,"daily":31},"jan_revision_anticipation":{"hourly":744,"daily":31}}`.

Cette régression isolée ne prouve pas qu'un assembleur de tokens réel est déjà corrigé. Si la prochaine grammaire composite intègre des données de publication, réutiliser cette fixture pour vérifier la jointure par champ, période et version, et séparer l'heure de réception. CUT et TWIN inchangés.
