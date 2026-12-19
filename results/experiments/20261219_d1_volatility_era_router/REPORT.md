# J+1 : la volatilité passée ne suffit pas à choisir la bonne époque d’entraînement
[Protocole](PROTOCOL.md) · [Code](run.py) · [Agrégats](aggregate.json). Deux experts de 690 origines chacun, entraînés sur 2013–14 ou 2015–16, figés avant les dates de contrôle. 730 labels natifs vérifiés en 2017–18, 731 en 2020–21. Le choix dépend seulement de la médiane des étendues des 30 bougies closes ; tout refit pendant le test est exclu.

| Bras | 2017–18 | 2020–21 |
|---|---:|---:|
| ancien | 50,28 % | 44,88 % |
| recent | 49,94 % | 51,93 % |
| moyenne | 51,21 % | 51,71 % |
| routeur | 49,58 % | 47,92 % |
| retard21 | 48,88 % | 47,71 % |
| TWIN | non affirmé | 56,32 % |

Le routeur choisit le fit 2013–14 567/730 fois tôt (15 changements d’expert) et 544/731 fois tard (11 changements). En 2020–21, il produit 103 corrections et 141 dégradations contre la moyenne fixe, borne sous −7,56 points. Contre son horloge retardée de 21 jours : +0,20 point, borne −1,76. Il est aussi sous la moyenne fixe en 2017–18. Les changements de modèle ne prouvent pas que le contexte choisit correctement : **pas de promotion, pas de réoptimisation de la fenêtre sur ces dates**.

Les centres de volatilité des deux époques d’entraînement sont différents, mais leur proximité avec l’origine ne garantit pas la proximité de la loi du prochain rendement. TWIN n’est pas évalué en 2017–18 faute de qualification causale pour cette référence. Deux sorties identiques (variables BLAS/OMP/MKL à un fil) avec `python run.py DOSSIER_2013_14 DOSSIER_2015_16 DOSSIER_2017_19 DOSSIER_2020_21 BANQUE_J1_GELÉE.npz`. Aucun prix ou signal individuel publié, aucune réserve.
