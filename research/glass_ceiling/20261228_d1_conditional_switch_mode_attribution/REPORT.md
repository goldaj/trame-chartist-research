# Attribution du gain local MODE (2018)

[Protocole avant analyse](https://github.com/goldaj/trame-chartist-research/blob/82e74e428940bd466a45e64980f059a39ec27101/research/glass_ceiling/20261228_d1_conditional_switch_mode_attribution/PROTOCOL.md) · [Code](run.js) · [Agrégats](metrics.json) · [Pilote original](../../../results/experiments/20261228_d1_median_chord_conditional_switch/REPORT.md)

**12/12 parités** BA et deltas bruts/bascules vérifiées. 12 000 permutations conditionnelles (1000 × deux strates calendrier × six fenêtres) préservent exactement le nombre de bascules par LAST et année/mois. Elles ne constituent ni un test indépendant ni une p-value de marché.

| DEV | LAST | MODE | inverse-LAST (diagnostic) | Bonnes réponses nettes vs LAST | Δ BA vs inverse | Borne vs inverse |
|---|---:|---:|---:|---:|---:|---:|
| 2015 | 44,059 % | 44,059 % | 55,941 % | 0 | -11,882 % | -20,109 % |
| 2016 | 53,068 % | 49,396 % | 46,932 % | -4 | 2,463 % | -2,136 % |
| 2017 | 46,597 % | 46,597 % | 53,403 % | 0 | -6,807 % | -12,562 % |
| 2018 | 44,368 % | 58,694 % | 55,632 % | 52 | 3,062 % | -1,229 % |
| 2019 | 51,005 % | 45,554 % | 48,995 % | -20 | -3,441 % | -8,191 % |
| 2020–21 | 57,362 % | 52,024 % | 42,638 % | -38 | 9,386 % | 4,711 % |

**2018 est réellement distinct du placement aléatoire sur ce lot**, conditionnellement au masque choisi : +52 bonnes réponses nettes vs LAST (148 réparations/96 dommages), 1/1000 permutations annuelles et 0/1000 mensuelles atteignent ce delta BA ; médiane +26 réponses, quantile 95 % +42/+40 respectivement. Toutefois une bonne partie du contraste provient du LAST inversé. L'inverse complet (non causal) atteint 55,632 % ; MODE 58,694 %, soit +11 bonnes réponses nettes et +3,062 points, borne −1,229 point. Cette amélioration relative demeure incertaine, et ne suffit pas à valider un sélecteur causal.

Le mécanisme a une inversion structurelle : en TRAIN avant 2018 la table MODE inverse LAST pour les deux cellules mode=MED et conserve LAST pour les deux cellules mode=AREA ; en 2019 et 2020/21, elle **inverse pour AREA et conserve pour MED**. Ce sont les décisions apprises à l'époque, pas des choix faits en regardant les résultats. En 2015 et 2017, aucune des quatre cellules ne change LAST. En 2020/21, MODE perd 38 bonnes réponses nettes ; 44,0 %/35,9 % des placements conditionnels égalent ou dépassent son delta. 

Cette attribution explique mieux le plafond : une règle d'activation peut être pertinente dans une époque, mais sa relation conditionnelle bascule et ne se transporte pas. Le gain local ne doit pas servir à retuner la méta-grammaire, ni à sélectionner 2018 comme réserve confirmatoire. Aucune nouvelle hypothèse optimisée, aucune réserve ouverte, aucun nouveau backtest marché compté. Rejouer `node run.js <CSV limité aux 3654 lignes> ../../../results/experiments/20261228_d1_median_chord_conditional_switch/metrics.json` (adapter chemins selon cwd).
