# Calibration équilibrée du routeur d'erreurs H+1

[Protocole](PROTOCOL.md) enregistré avant calcul (`95e8d6d5557d11001027b5210c895ddfcfad8b4c`). 16 archives SHA-256, 1 024 fixtures de codes et 16 200 combinaisons de comptes vérifiées, deux replays identiques. 14/14 résultats antérieurs reproduits exactement (BA, delta, borne, bascules, réparations, dommages vs témoins), 10 évaluations nouvelles. Même support, même décodeur gelé janvier–juin 2018 et routeur juillet–décembre 2018.

| Bras équilibré | Août–sept. 2019 BA % | Nov.–déc. 2019 BA % | Borne Δ vs COUNT8 (pp) | Changements vs non pondéré |
|---|---:|---:|---:|---:|
| STATIC-BAL | 55.370 | 56.944 | 0.000 / 0.000 | 0 / 0 |
| ERR1-BAL | 55.370 | 56.944 | 0.000 / 0.000 | 0 / 0 |
| ERR8-BAL | 55.123 | 56.789 | -0.587 / -0.530 | 0 / 0 |
| STREAK-BAL | 55.370 | 56.944 | 0.000 / 0.000 | 0 / 0 |
| DELAY-BAL | 54.768 | 57.141 | -1.119 / -0.151 | 0 / 0 |

**Zéro décision changée** par l'équilibrage de la fonction d'objectif : 5 × 2 fenêtres, 14 250 comparaisons décisionnelles appariées. Contrairement à J1, cette correction ne remédie à aucun biais observé sur les sorties H1. STATIC/ERR1/STREAK restent exactement COUNT8. ERR8 55,123/56,789 % (5R8H puis 6R8H) et DELAY54,768/57,141 % (3R11H puis 8R5H). La seconde fenêtre DELAY a sa borne vsCOUNT −0,151 pp et la première −1,119 pp. La règle équilibrée ne crée aucun signal additionnel et ne démontre pas l'égalité en tous marchés ; ne pas compter les deux objectifs comme nouvelles grammaires décisionnelles ici. Réserve fermée ; pas de promotion.

[Code](runner.py) · [Métriques](METRICS.json).
