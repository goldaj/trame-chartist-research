# H+1 : une fermeture seule ne suffit pas pour atteindre 60 %

[Protocole](PROTOCOL.md) · [Code](check.py). CUT : **55,714 %** sur **43 800 origines** appariées, avant 2022. Pour chaque fenêtre on suppose, à dessein irréalistement, que toutes les erreurs CUT couvertes sont corrigées, sans aucune nouvelle erreur. Tous les cas restent au dénominateur.

| Événement conservé | Âge max. | Origines | Erreurs CUT couvertes | Plafond |
|---|---:|---:|---:|---:|
| Fermeture | 0 h | 2 050 | 884 | 57,734 % |
| Fermeture | 1 h | 4 100 | 1 791 | 59,804 % |
| Fermeture | 4 h | 8 161 | 3 609 | 63,952 % |
| Aire nulle et résidu non nul | 0 h | 18 | 7 | 55,730 % |
| Aire nulle et résidu non nul | 1 h | 36 | 16 | 55,751 % |
| Aire nulle et résidu non nul | 4 h | 71 | 30 | 55,783 % |

La correction limitée à la fermeture ou l'heure suivante ne peut pas suffire seule pour 60 %. À 4 h, le plafond dépasse le seuil, **mais il faudrait corriger au minimum 51,9 % du poids d’erreur disponible, sans introduire de nouvelles erreurs**. Ce diagnostic ne démontre ni gain ni prédictibilité ; aucune sélection ni aucun entraînement. Le cas rare d’aire nulle est exclu comme signal unique.

Copier le [parseur gelé](../20261212_h1_noncommuting_closure_coverage/check.py) à côté de ce script sous `closure_input.py`, lancer depuis les historiques `PYTHONPATH=. OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 python chemin/check.py`. Empreintes contrôlées dans le script, fixture causale réussie, 0,62 s avec cache. Réserve fermée.