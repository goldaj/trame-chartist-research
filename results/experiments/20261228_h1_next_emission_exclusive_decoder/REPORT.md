# H+1 · transfert du décodeur des événements exclusifs

[Protocole avant score](https://github.com/goldaj/trame-chartist-research/blob/cdf2a7ce53c823225fd63a798ca4fed6a91afe5a/results/experiments/20261228_h1_next_emission_exclusive_decoder/PROTOCOL.md) · [Code](run.py) · [Agrégats](metrics.json).

34 évaluations causales (26 relectures +8 nouvelles), deux oracles séparés. 26/26 parités exactes BA/brut/NLL, 729 fixtures marginalisation et 1 562 masques synthétiques, 16 SHA, 8 740 TRAIN et deux DEV de 1 444 origines. Inclusion du couple vrai contrôlée a posteriori partout. Transfert de la règle J+1 sans réglage.

| Mesure | Août–sept. | Nov.–déc. |
|---|---:|---:|
| E vrais exclusifs | 138 | 122 |
| E sélectionnés exclusifs (légal) | 56 | 67 |
| E justes parmi les sélections | 17 | 14 |
| Y justes parmi les sélections | 32 | 40 |
| LAST justes parmi les sélections | 33 | 37 |
| LAST BA | 55,058 % | 56,932 % |
| LEGAL-TOP1-EXCL BA | 54,986 % | 57,138 % |
| ORACLE-EXCL BA (non causal) | 59,399 % | 60,952 % |

**Même phénomène qu'à J+1.** Si le vrai événement était connu, le décodeur logique corrigerait 63 et 58 erreurs LAST sans dégradation, bornes +3,522 et +3,256 points. Mais le vrai E dépend de la clôture future et ne peut pas être utilisé pour prévoir cette clôture. Côté causal, sélection exclusive de 56/67 cas ; 17/14 E correctement identifiés, précision 30,36/20,90 %, rappel 12,32/11,48 % des E vrais exclusifs, loin du top1 global de 85,873/86,704 %. 2 réparations et 3 dégradations puis 7 et 4, −1/+3 réponses correctes, bornes −0,352/−0,142 point. TOP1-EXCL, LEGAL et LAG-PG donnent les mêmes agrégats. STALE-EXCL −2/−7 réponses. La cohérence du décodeur ne crée pas une information exploitable sur les événements minoritaires.

Aucune promotion ni retune. Les nouveaux bras durs n'ont pas de NLL attribuée. Ne pas traiter 60,952 % comme score causal, ni comparer CUT sur dates distinctes. Réserve 2022–26 intacte, aucun prix, projection individuelle ou conseil de placement publié.
