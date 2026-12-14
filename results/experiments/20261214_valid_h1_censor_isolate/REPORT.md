# VALID · CENSOR seul dépasse le témoin d’oracle, pas la prévision transférable

[Protocole](PROTOCOL.md) · [Code](check.py) · [Métriques](metrics.json)

Sur **43 800 origines**, en n’autorisant que CUT ou CENSOR min5, l’oracle vaut **66,995 %** contre **66,257 %** pour la médiane de 4 096 rotations appariées, aucune n’atteignant le score total. Sur 2020, **67,293 contre 66,779 %** (0,83 % rotations au moins égales) et sur 2021 **63,814 contre 63,433 %** (4,13 %). Ce contrôle fixe les volumes mois par mois et le sens de CUT, mais ne prouve pas une relation exploitable avant la clôture.

| Choix causal | 2020 (8 760 h) | 2021 (8 760 h) |
|---|---:|---:|
| CUT | 56,830 % | 53,807 % |
| Choisir la plus grande marge | 56,238 % | 53,124 % |
| Tertiles des marges seul | 56,830 % | 53,807 % |
| Tertiles des marges et signe CUT | 56,606 % | 53,948 % |

Le dernier routeur fait 42/65 corrections/dégradations en 2020, puis 54/43 en 2021 ; le faible écart positif 2021 est atteint ou dépassé par 11,55 % des rotations appariées. La règle sans signe ne choisit jamais de changer. La priorité n’est pas de retoucher les seuils de confiance : tester un descripteur indépendant du chemin des dernières minutes, pas seulement la distance de deux sorties au seuil, avec témoin de même support et calendrier. Aucun 60 % confirmé, pas de réserve ni de cas publiés.

Rejeu : `python check.py CUT54.npz CENSOR115.npz` (empreintes dans le code).