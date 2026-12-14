# H+1 · Revenir à un ratio simple ne suffit pas à prédire la suite

[Protocole](PROTOCOL.md) · [Code](check.py) · [Agrégats](metrics.json)

| TRAIN | Test | CUT | Aire d’excursion | Bascule de ratio | Dernier pas | Net de la fenêtre fermée | Borne basse aire − CUT |
|---|---:|---:|---:|---:|---:|---:|---:|
| long (17082 émissions) | 2020 | 56.819 % | 56.891 % | 56.746 % | 56.819 % | 56.844 % | -0.019 pt |
| long (17082 émissions) | 2021 | 53.813 % | 53.676 % | 53.460 % | 53.802 % | 53.618 % | -0.238 pt |
| near (5834 émissions) | 2021 | 53.813 % | 53.594 % | 53.484 % | 53.641 % | 53.687 % | -0.394 pt |

5 834 et 5 187 émissions, dont 5 117 et 4 407 avant le dernier bloc. Le signe d’aire est opposé à celui du pas fermant dans 5 185 et 4 600 cas, soit près de 89 % : le mécanisme encode souvent une forme géométrique de retour, pas un signal distinct de marché. À même masque, on compte seulement 38 et 42 bascules pour l’aire du TRAIN long (22/16 puis 15/27 réparations/nouvelles erreurs). Le petit écart positif en 2020 ne se transfère pas et toutes ses bornes de contraste sont négatives.

Le contrôle UTC de l’origine, la symétrie par inversion des signes, la stabilité de préfixe et les scores CUT de référence sont vérifiés. Ne pas promouvoir. Rejeu : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python check.py DOSSIER_MINUTES CUT54.npz`. Aucun prix ou cas unitaire, aucun ordre ni réserve.
