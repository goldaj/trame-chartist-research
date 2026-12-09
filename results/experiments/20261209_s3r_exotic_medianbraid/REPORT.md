# H1-822 · MEDIANBRAID : attendre que les deux médianes échangent leur place

On mémorise la première clôture entre la médiane civile des prix et leur médiane pondérée par volume. Le fragment ne ferme qu’à une nouvelle clôture entre elles, où leurs places sont inversées. Cela se produit sur **8,52 %** des heures en 1 min, contre **73,62 %** si le premier entre-deux suffit. À 5 min, trois fenêtres seulement se ferment, alors que le départ à la quatrième observation laisse trois instants possibles : cette comparaison change aussi la capacité à observer une première situation puis son inverse.

| Même MONITOR, 43 800 origines | Délai de fermeture médian | Direction H+1 équilibrée, TRAIN long |
|---|---:|---:|
| CUT | — | 55,714 % |
| Inversion des médianes, 1 min | 21 min | 55,692 % |
| Premier entre-deux, 1 min | 11 min | 55,694 % |
| Inversion, volume retardé d’une minute | 21 min | 55,667 % |
| Inversion, 5 min | 30 min (3 cas) | 55,714 %, zéro décision changée |

Avec 34 619 heures TRAIN au lieu de 17 416, le candidat passe de 55,668 % à 55,692 %, **+0,024 point** (IC mensuel [−0,022 ; +0,068]). Face à CUT : **−0,022 point** (IC [−0,043 ; −0,002]) et 34 décisions modifiées. L’inversion apporte une frontière différente mais pas de gain de direction ; le 5 min est trop rare pour établir une comparaison prédictive.

[Protocole avant exécution](PROTOCOL.md), [code](../../../research/token_grammar/medianbraid_h1_822.py), [agrégats](metrics.json). Deux répliques identiques des métriques et sorties privées. `PYTHONPATH=$PWD/deps:$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/medianbraid_h1_822.py exotic822/a`. Or prévu sur support apparié après cotation, réserve fermée, aucun ordre.
