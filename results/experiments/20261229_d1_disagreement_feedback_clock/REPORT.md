# Feedback des désaccords J+1 : horloge événementielle ou calendrier

Préenregistrement [11a468c1](https://github.com/goldaj/trame-chartist-research/commit/11a468c1070b07f970ce2dd55429d9a463377e5b) : [protocole](PROTOCOL.md), [code](run.js), [agrégats](metrics.json). Réserve 2022–2026 fermée. Résultats exploratoires, aucun modèle promu.

**Question.** L'ordre des deux derniers gains/pertes relatifs effectivement connus est-il un jeton utile pour le prochain seul arbitrage, indépendamment du calendrier et de la fréquence ? Les experts LAST/COUNT8 restent gelés. Les deux bras ONLINE voient la réponse réelle uniquement après la décision, conformément à l'idée de feedback du 15 décembre. Pas de réentraînement de ces experts.

| TEST | n | Désaccords | Oracle | LAST | COUNT8 | GLOBAL | E1 | E2 | BAG2 | SECOND | E2-LAG2 | DAY2 | E2-INVERSE | E2-ONLINE | DAY2-ONLINE |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 2015 | 365 | 239 | 82,481 | 44,059 | 55,274 | 55,274 | 48,845 | 48,845 | 50,921 | 55,274 | 48,146 | 50,356 | 50,488 | 53,247 | 52,583 |
| 2016 | 366 | 212 | 80,055 | 46,932 | 54,954 | 54,954 | 54,954 | 54,954 | 54,954 | 54,954 | 54,954 | 54,066 | 46,932 | 54,954 | 54,863 |
| 2017 | 365 | 214 | 80,296 | 53,403 | 49,180 | 49,180 | 49,180 | 50,086 | 50,086 | 49,180 | 49,656 | 52,851 | 52,497 | 48,381 | 50,486 |
| 2018 | 365 | 95 | 66,458 | 55,632 | 51,347 | 51,347 | 51,347 | 54,088 | 54,088 | 51,347 | 52,238 | 52,443 | 52,891 | 53,592 | 53,076 |
| 2019 | 365 | 229 | 81,052 | 48,995 | 50,239 | 50,239 | 48,694 | 49,059 | 49,059 | 50,239 | 50,954 | 48,777 | 50,174 | 47,431 | 49,243 |
| 2020–21 | 731 | 232 | 71,001 | 57,362 | 52,992 | 57,362 | 54,117 | 54,623 | 55,876 | 56,614 | 55,208 | 54,721 | 55,732 | 55,983 | 55,079 |

Le plafond oracle utilise les réponses futures, il ne s'agit pas d'une prévision. Il dépasse 60 % dans chaque fenêtre, mais il n'établit nullement l'existence d'un sélecteur praticable. Sur 2020–21, 232 désaccords sur 731 ; E2 n'a aucune cellule inédite ou sous la garde de 12, et diffère de son témoin événementiel décalé dans 159/232 états. Le choix E2 diffère du BAG2 dans 53/232 désaccords (les mêmes cas pour l'évaluation). Le gain de représentation ne devient pas un gain fiable de décision.

| Bras | Réparations | Dommages | Borne vs LAST (pp) | vs GLOBAL | vs BAG2 |
|---|---:|---:|---:|---:|---:|
| E2 | 79 | 101 | -6,091 | -6,091 | -2,708 |
| BAG2 | 57 | 70 | -4,331 | -4,331 | 0,000 |
| E2-LAG2 | 45 | 60 | -4,434 | -4,434 | -2,873 |
| DAY2 | 79 | 101 | -5,897 | -5,897 | -2,845 |
| E2-ONLINE | 18 | 28 | -3,028 | -3,028 | -2,473 |
| DAY2-ONLINE | 28 | 45 | -3,984 | -3,984 | -3,055 |

E2 récent 54,623 % contre LAST 57,362 %, BAG2 55,876 %, DAY2 54,721 % et E2-LAG2 55,208 %. Le feedback E2-ONLINE réduit fortement les bascules (46 au lieu de 180) mais reste sous LAST à 55,983 %, borne -3,028 pp. En 2019, E2-ONLINE descend à 47,431 %. En 2018, E2 surpasse GLOBAL à la borne +1,284 pp, mais est inférieur à LAST et identique à BAG2 en décisions ; pas de transport. Les témoins simples gagnent parfois davantage. La suite ne doit pas retuner les deux historiques de victoires sur ces mêmes fenêtres.

**Contrôles** : 1093 fixtures ternaires pour états d'historique, 156 vérifications de préfixe, 12/12 BA des experts parentes reproduites (écart max 0), identités des deux replays JSON, 3478 et 3567 ms dans le V8 du Dot. 72 scores dont 12 reprises et 60 nouveaux ; 6 plafonds diagnostiques. Un seul calcul à la fois, aucun GPU. Exécution reproductible : `node run.js <csv-admis-2012-2021>` (le fichier complet est refusé). Borne de différence appariée, pas borne absolue de 60 %. Ni prix ni prédictions par origine fournis. Pas de test confirmatoire ou de comparaison TWIN exacte par origine.
