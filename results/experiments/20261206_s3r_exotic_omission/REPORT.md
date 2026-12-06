# H1-153 · OMISSION

**On prévoit mieux les impulsions de volume, pas le sens du BTC qui suit.** Avant chaque heure, ajouter le temps depuis la dernière impulsion au calendrier UTC abaisse le Brier de l'événement de **0,14468 à 0,13387 (−7,47 %)** sur 43 800 origines. Une impulsion est une heure de volume supérieur au double de sa médiane horaire passée. Sur les **1 993** heures où le modèle prévoit une impulsion avec une probabilité d'au moins 50 %, elle manque dans **926** cas. Le meilleur score d'événement ne signifie pas une calibration parfaite : par exemple, dans le groupe p <20 %, la prévision moyenne vaut 12,39 %, et 8,98 % d'impulsions sont observées.

| Direction H1 | Précision équilibrée | Brier directionnel |
|---|---:|---:|
| CUT seul | 55,714 % | 0,245642 |
| CUT + impulsion ou silence inattendu | 55,670 % | 0,245606 |
| CUT + surprise avec calendrier seul | 55,632 % | 0,245611 |
| CUT + événement et prévision séparés | 55,649 % | 0,245630 |

La surprise fait **−0,044 point** face à CUT (IC apparié mensuel 95 % [−0,153 ; +0,071]), et change 551 décisions. Pas de gain établi face aux marges ou à l'horloge seule, ni test comparatif sur l'écart de Brier directionnel. La fixture positive donne environ 65 % lorsqu’on injecte un lien connu entre signe et surprise, contre environ 50 % pour les marges et le témoin nul. Elle vérifie le mécanisme de représentation, pas une capacité réelle à atteindre 60 %. Les probabilités de volume sont ajustées en avant par année et utilisées hors pli, aussi pour le TRAIN de direction ; rien n'utilise le futur.

[Protocole avant analyse](../../../research/s3r_exotic/PROTOCOL_153_OMISSION.md) · [Code](../../../research/s3r_exotic/omission.py) · [Mesures, cellules et calibration](metrics.json). Fixtures causalité, silence et échelle de temps passées, CUT reproduit au bit près, replay exact. Commande : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.s3r_exotic.omission --manifest input-manifest.json --out exotic153`. Réserves intactes.
