# H1-949 · PHASECANCEL à la minute, cinq minutes et l’heure

Même règle de phases sur douze corps de chaque échelle, tous déjà clos. **43 794 origines** ont les trois séries requises ; les six restantes gardent CUT. TRAIN long : 34 169 origines communes ; TRAIN court : 17 370. Les trois échelles ferment respectivement sur 2 703, 3 120 et 3 107 origines ; leur union permet une correction sur 8 307 heures, sans changer l’horizon prédit.

| Variante, TRAIN long | Précision équilibrée |
|---|---:|
| CUT | 55,714 % |
| Minute | 55,674 % |
| Cinq minutes | 55,676 % |
| Heure | 55,727 % |
| Fusion des trois échelles | 55,646 % |
| Fusion à durée fixe | 55,658 % |

La fusion change 220 décisions. Δ contre CUT −0,069 point, IC mensuel apparié [−0,145 ; +0,004] ; Brier pratiquement inchangé, 0,245637 contre 0,245642. Le témoin à TRAIN court de l’heure atteint 55,743 %, sans établir une amélioration ni justifier de choisir cette version. Davantage d’émissions à plusieurs échelles ne suffisent pas ici.

[Protocole](PROTOCOL.md) · [Code](../../../research/token_grammar/phasescale_h1_949.py) · [Agrégats](metrics.json). Deux lectures identiques ; fenêtres manquantes distinguées des bougies sans transaction, réserve fermée, même mécanisme canonique. Reproduction : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONPATH=. timeout 60 python research/token_grammar/phasescale_h1_949.py out/phasescale`.
