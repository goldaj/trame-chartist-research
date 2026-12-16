# NFCI : contrôle de six instantanés historiques

À partir du [protocole gelé](PROTOCOL.md), six CSV datés d’[ALFRED](https://alfred.stlouisfed.org/series?seid=NFCI) ont été récupérés sur deux fenêtres préfixées, mars 2020 et septembre 2021. Requêtes limitées à des dates et observations pré-2022. Chaque en-tête répète la date de millésime demandée ; les dernières observations sont les vendredis antérieurs et permettent quatre couples consécutifs de semaines de référence. Une récupération datée d'ALFRED établit l'état de la série à cette date dans l'archive, pas l'heure exacte de réception ni l'absence d'une publication antérieure. Le millésime du 9 septembre est un jeudi, compatible avec la règle des jours fériés, sans mesure de l'heure réelle.

| Millésime r | Deux semaines se terminant les | Mouvement M | Révision R | Différence des vedettes M + R |
|---|---|---:|---:|---:|
| 2020-03-18 | 2020-03-06 → 2020-03-13 | +0,10000 | +0,09000 | +0,19000 |
| 2020-03-25 | 2020-03-13 → 2020-03-20 | +0,16000 | +0,15000 | +0,31000 |
| 2021-09-09 | 2021-08-27 → 2021-09-03 | −0,00222 | −0,01555 | −0,01777 |
| 2021-09-15 | 2021-09-03 → 2021-09-10 | −0,00631 | −0,00466 | −0,01097 |

R modifie l'amplitude dans les quatre cas, sans changer le signe de M dans ces exemples. Deux cas de crise et deux cas ordinaires ne permettent pas d'attribuer une valeur prédictive au token. L'affichage passe de deux décimales dans les fichiers de mars à cinq en septembre dans ce lot ; ces six points ne datent ni n'expliquent la rupture. Ne pas traiter des valeurs proches de zéro comme directement comparables sans qualifier la quantification.

Reproduction : `https://alfred.stlouisfed.org/graph/alfredgraph.csv?id=NFCI&vintage_date=DATE&cosd=DEBUT&coed=DATE`. Pour mars, DEBUT=2020-02-14 ; pour septembre, DEBUT=2021-08-13. SHA-256 des fichiers reçus :

| Date | SHA-256 |
|---|---|
| 2020-03-11 | `427eb3b6366e7dca01a198aa7350f9be960dbde6e3b0b7e4356f97a1ecaf9e5b` |
| 2020-03-18 | `d3be18e2751ef96addc56c173a7a86fb264ac64ad804fbbe6605da0c96eb56b8` |
| 2020-03-25 | `ce319a17e7bad60efb9c5e54f36e3e0afdd9682d04a103921a104a1c0b09623f` |
| 2021-09-01 | `fcc0f0e6ac44cfcf481694658af8ffe676bdb251a7660251af55f626d190e89c` |
| 2021-09-09 | `24bdaa4fec2d532d2169f610736ab87816a629b3af0b6686916d81e0f9967319` |
| 2021-09-15 | `d69e40e264b7a16a6951db2135d4b6523f0db9076616537115857330fcf23b40` |

Les six téléchargements ont abouti au nouvel essai. Aucun prix BTC, aucun backtest, aucune réserve ouverte. Avant test : relever le calendrier ALFRED, qualifier l'origine UTC conservatrice, puis constituer les cohortes indépendamment des scores. Ne pas généraliser à partir de ces quatre calculs.

## Confirmation des jours dans le calendrier ALFRED

La [liste officielle des dates du communiqué 221](https://alfred.stlouisfed.org/release/downloaddates?ff=txt&rid=221) contient les six dates : 11, 18 et 25 mars 2020, puis 1, 9 et 15 septembre 2021. Elle ne contient pas le mercredi 8 septembre entre ces éditions. La note d'ALFRED précise que la date peut provenir de la source, du fournisseur ou du premier jour observé par FRED, et que la liste couvre tout le communiqué, pas forcément chaque série. La comparaison des CSV NFCI confirme une nouvelle semaine de référence pour chaque paire ici. La date d'archive est attestée ; l'heure de réception ne l'est pas.

En appliquant strictement le filtre déjà fixé (premier minuit UTC après la fin du jour de publication à New York), les quatre origines théoriques sont 20 et 27 mars 2020, 11 et 17 septembre 2021 à 00:00 UTC. Ce ne sont pas des origines encore jointes aux données BTC, ni un arbitrage sur la disponibilité à H+1. Aucun score.
