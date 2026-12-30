# J+1 · Le plafond de sélection par signature n'est pas le plafond de la liste d'experts

[Protocole](PROTOCOL.md) · [Code](run.js) · [Agrégats](metrics.json). Préenregistrement `d513aadb216f70ce6562365efd430e731a0a0690`, 312/312 BA parent reproduites ; deux replays identiques 9,386 et 8,916 s, 26 825 fixtures parent et 116 préfixes. Ce diagnostic ne compte pas comme nouvelle prévision.

Pour une signature observable (k) calculée avec les têtes gelées, deux origines possédant le même (k) imposent la même décision à un sélecteur déterministe de cette signature seule. Avec (n_0,n_1) les effectifs MONITOR globaux de chaque classe, le meilleur sélecteur **après lecture des vraies réponses** a BA :
`U = 0,5 × Σ_k max(n_{k,0}/n_0, n_{k,1}/n_1)`
La perte irréductible de cette classe de fonctions est (1-U). Le contrôle avec support CAL fixe LAST dans les cellules peu ou pas rencontrées, et maximise uniquement les autres cellules. Ces plafonds sont conditionnels aux partitions spécifiées, pas des limites de tout algorithme possible. Le décodeur ne reçoit aucune réponse future en production ; les nombres ci-dessous sont exclusivement des diagnostics rétrospectifs.

## 2020–21 · 731 jours, LAST 57,362 %

| Signature | Cellules | Origines en cellules mixtes | Origines inconnues en CAL | Plafond sans contrainte | Plafond ≥1 CAL | Plafond ≥5 CAL (origines éligibles) |
|---|---:|---:|---:|---:|---:|---:|---:|
| LAST | 2 | 731 | 0 | 57,362 % | 57,362 % | 57,362 % (731) |
| BINARY-COUNT | 34 | 724 | 12 | 59,608 % | 59,433 % | 59,280 % (673) |
| BINARY-VECTOR | 583 | 160 | 595 | 91,791 % | 61,453 % | 57,362 % (0) |
| SOFT-MARGINS | 16 | 729 | 12 | 57,512 % | 57,414 % | 57,365 % (697) |
| BINARY+MARGINS | 626 | 115 | 628 | 93,722 % | 59,997 % | 57,362 % (0) |
| CONTINUOUS-VECTOR | 730 | 2 | 730 | 99,874 % | 57,362 % | 57,362 % (0) |
| TOKEN-VECTOR | 730 | 2 | 730 | 99,874 % | 57,362 % | 57,362 % (0) |

**Résultat important : ni la taille du désaccord, ni les résumés de confiance déjà testés ne suffisent à atteindre 60 % dans cette fenêtre, même si on connaît les réponses.** Le comptage binaire est borné à 59,608 % sans aucune restriction de sélection ; le triplet des marges à 57,512 %. Avec cinq exemples CAL, 59,280 % et 57,365 %. Le défaut n'est donc pas seulement un mauvais réglage de la sélection d'experts : ces deux partitions partagent trop d'origines de classes opposées.

La signature binaire complète augmente le plafond à 91,791 %, mais 595/731 origines n'ont pas cette signature en CAL, aucune ne possède cinq occurrences CAL. Ajouter les marges augmente le plafond à 93,722 % mais augmente aussi les inconnues de 595 à 628, sans support ≥5. Les vecteurs continu et de tokens identifient 730 cellules pour 731 origines (une seule collision mixte) et arrivent à 99,874 % ; **730/731 sont inconnues en CAL et aucune n'a cinq occurrences**. Un oracle proche de 100 % peut ainsi être produit presque exclusivement par l'identité de l'origine, sans règle répétable.

## Contrôle de transport des plafonds à support CAL ≥5

| Fenêtre | LAST ajusté | Compte binaire | États de marges | Vecteur binaire | Vecteur continu | Tokens intégraux |
|---|---:|---:|---:|---:|---:|---:|
| 2015 | 44,059 % | 58,801 % | 55,626 % | 44,059 % | 44,059 % | 44,059 % |
| 2016 | 46,932 % | 57,463 % | 53,874 % | 48,342 % | 46,932 % | 46,932 % |
| 2017 | 53,403 % | 61,480 % | 56,782 % | 53,403 % | 53,403 % | 53,403 % |
| 2018 | 55,632 % | 62,367 % | 56,063 % | 55,632 % | 55,632 % | 55,632 % |
| 2019 | 48,995 % | 59,414 % | 56,225 % | 48,995 % | 48,995 % | 48,995 % |
| 2020–21 | 57,362 % | 59,280 % | 57,365 % | 57,362 % | 57,362 % | 57,362 % |

Le comptage seul a un plafond supporté ≥5 supérieur à 60 % en 2017–18, mais n'atteint pas 60 % en 2019–21. Aucune origine des vecteurs continus/intégraux n'est éligible à cinq CAL dans les six fenêtres. Une table fixée sur ces vecteurs avec repli LAST est donc identique à LAST sur ce support. Ceci ne condamne pas les méthodes qui généralisent entre cellules par une structure préannoncée, ni les sélecteurs qui ajoutent une information historique indépendante ou un état causal variable. Mais la structure doit apporter une **distinction répétable**, plutôt qu'augmenter le nombre de clés jusqu'à mémoriser les réponses.

**Décision :** arrêter de rechercher l'oracle libre à 100 % comme objectif autonome. Préenregistrer des partitions qui restent assez différentes pour laisser un plafond supérieur à 60 %, mais ont un support de calibration réel, puis tester le transport sans utiliser les labels MONITOR pour construire la partition. Aucune nouvelle évaluation prédictive, aucune promotion, réserve fermée.
