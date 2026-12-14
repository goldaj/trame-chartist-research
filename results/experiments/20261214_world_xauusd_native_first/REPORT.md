# XAU/USD : petit avantage horaire sur le bid de l’or, pas à la séance suivante

[Protocole](PROTOCOL.md) · [Code](check.py) · [Agrégats](metrics.json). Modèles ajustés sur 2020, évalués sur 2021. Bid M1 HistData, UTC pour l’heure et 16 h New York pour la séance. XAU/USD n’est pas GLD, PAXG, le fixing ou un prix d’exécution.

| Cible (TRAIN / test) | Rendements seuls | + Aire de franchissement strict | + Aire du premier retour |
|---|---:|---:|---:|
| Heure suivante (2 899 / 2 986) | 52,113 % | **52,315 %** | 48,869 % |
| Séance suivante (158 / 159) | **54,189 %** | 53,855 % | 46,671 % |

H+1 : 1 114 émissions strictes, seulement 38 décisions changées (22 réparations, 16 dommages). **+0,202 point** et borne exploratoire mensuelle à 95 % **+0,00022 point**, pratiquement zéro ; un seul millésime de test, aucune confirmation. Le contrôle premier retour perd 3,245 points. À J+1, 51 émissions strictes font 11 réparations, 13 dommages et une perte de 0,335 point ; la règle de douze ancres complètes réduit fortement le support par rapport aux 242 paires brutes. Ni l’objectif BTC, ni un gain transportable ne sont démontrés. Une réplication chronologique à cohortes identiques sur historique XAU plus ancien est préférable à une optimisation sur 2021.

Rejeu : `OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 python check.py DOSSIER_DES_DEUX_ZIP`. Archives vérifiées par SHA-256, aucune remise en ordre contradictoire acceptée, pas de prix ni cas individuels publiés ; aucune réserve ouverte.
