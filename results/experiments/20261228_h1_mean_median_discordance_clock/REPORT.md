# H+1 — horloge moyenne/médiane : mêmes décisions que LAST

[Protocole avant score](https://github.com/goldaj/trame-chartist-research/blob/3f6ffd9eba1d6836ec0aa170956da252b869c259/results/experiments/20261228_h1_mean_median_discordance_clock/PROTOCOL.md) · [Code](run.py) · [Agrégats](metrics.json)

18 évaluations, 16 SHA natifs vérifiés, 8 740 TRAIN 2018 et deux lots de 1 444 origines 2019. 18 026 fixtures, 413 416 contrôles, 24 mots à frontières synthétiques distinctes et 1 934 durées retardées exactes. Aucun nouveau téléchargement.

| Bras | Août–septembre BA | Nov.–déc. BA | Bascules vs LAST (2 lots) | Réponses nettes (2 lots) |
|---|---:|---:|---:|---:|
| LAST | 55,058 % | 56,932 % | 0/0 | 0/0 |
| AGE | 55,058 % | 56,932 % | 0/0 | 0/0 |
| LENGTH | 55,058 % | 56,932 % | 0/0 | 0/0 |
| EMIT | 55,058 % | 56,932 % | 0/0 | 0/0 |
| MED | 55,058 % | 56,932 % | 0/0 | 0/0 |
| UNIT | 54,698 % | 56,724 % | 5/5 | -5/-3 |
| FIX4 | 55,058 % | 56,932 % | 0/0 | 0/0 |
| CLOCK-LAG | 55,051 % | 56,049 % | 58/68 | 2/-12 |
| TOKEN-LAG | 55,058 % | 56,932 % | 0/0 | 0/0 |

MED ferme 245/235 fois dont 146/129 déclenchements, UNIT 230/227 dont 107/99 ; FIX4 361/361. Tokens MED distincts du fixe sur 1 401/1 405, d'UNIT sur 683/471, du CLOCK-LAG sur 774/773 origines. Malgré des frontières largement différentes, MED, AGE, LENGTH, EMIT, FIX4 et TOKEN-LAG donnent **exactement LAST sur les 2 888 décisions**. UNIT modifie 5+5, avec −5/−3 bonnes réponses ; CLOCK-LAG +2/−12, bornes −0,816/−1,691 point. Ne pas confondre identité décisionnelle sur ce support avec identité des tables sur tout l'alphabet.

La piste n'établit ni gain de direction ni transfert du résultat local 2017 de J+1. Aucune optimisation des seuils. Rejouer : `python run.py Q1Q2 Q3 Q4 mois2019`. Données bornées, aucune réserve, aucun prix ou décision individuelle publié.
