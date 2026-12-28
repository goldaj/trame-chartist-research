# Attribution du masque de changements de LAG30 — BTC J+1

[Protocole avant calcul](https://github.com/goldaj/trame-chartist-research/blob/3d369583106d035c32dd238f1e5b19243b1e1cd8/research/glass_ceiling/20261228_d1_lag_reliability_mask_attribution/PROTOCOL.md). 20 replays, 20/20 anciens couples BA et précision brute reproduits, 8 704 fixtures et 8 000 tirages de placebo des décisions déjà obtenues. COUNT complet inchangé et constant par strate ; chaque tirage conserve nombre de changements, calendriers, signes émis par strate, et nombre de bonnes réponses n'est jamais utilisé pour sélectionner un tirage. Diagnostic exploratoire, aucun modèle promu, aucune réserve.

## Répartition du gain de LAG30 vs COUNT complet

| Année | Changements | Réparations | Dommages | Net | Écart BA |
|---|---:|---:|---:|---:|---:|
| 2019 | 93 | 47 | 46 | 1 | -0.494 pp |
| 2020 | 29 | 17 | 12 | 5 | 0.202 pp |
| 2021 | 31 | 19 | 12 | 7 | 1.756 pp |

Sur 2020/21, le score total LAG30 59,954 % vs COUNT 59,011 %, +12 correctes et +0,944 point, borne descriptive −0,314. Les deux années ont un gain brut (+5/+7), mais concentré sur les états de hausse récente avec un nombre limité de pairs haussiers : états 4/5 représentent 26 changements et +12 nettes à eux seuls (7R2H et 12R5H). État 6 : 30 changements, 15R15H ; état 7 +1, état 1 −1. Les réparations sont toutes des hausses. Les BA par état utilisent des dénominateurs différents, elles ne s'additionnent pas.

## Nuls de la même taille de masque sur 2020–21

| Strate | Placebo | Net médian | Quantile 95 % net | Part au moins aussi bonne que LAG30 |
|---|---|---:|---:|---:|
| COUNT × year | shuffle | 0 | 10.0 | 4.3 % |
| COUNT × year | rotate | 0 | 10.1 | 5.0 % |
| COUNT × month | shuffle | 6 | 14.0 | 12.9 % |
| COUNT × month | rotate | 6 | 14.0 | 11.9 % |

La comparaison annuelle est encourageante localement (4,3/5,0 % des placebos égalent/dépassent), mais les nuls mensuels, qui conservent aussi la répartition des changements dans le calendrier plus fin, reproduisent médianement +6 correctes des +12 observées ; 12,9/11,9 % égalent ou dépassent. Sur 2019, 53,5–66,9 % égalent/dépassent LAG30, dont le gain BA est négatif. Les rotations sont circulaires dans les occurrences d'un état, pas dans la séquence complète de marché. Ces fréquences de diagnostic ne sont **pas des p-values** ni une preuve de hasard ou d'impossibilité ; elles montrent que le résultat est sensible au choix de nul et que la répartition des activations explique une partie du point brut. Aucun 60 % confirmé. [Mesures](metrics.json), données natives et dates inchangées.
