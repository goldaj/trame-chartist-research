# H1-959 · LATTICESCALE, clôtures réalignées
Les trois échelles utilisent maintenant une même **heure de clôture**, t−3 h. L'ancien pilote utilisait une dernière minute 59 minutes plus récente que l’heure. Les prédictions de la tête H1 seule sont identiques octet pour octet ; la fusion réalignée change 724 décisions par rapport à la fusion aux horloges décalées, sur les mêmes 43 800 origines.

| Variante, entraînement long | Précision équilibrée |
|---|---:|
| CUT | 55,714 % |
| H1 seule | 55,754 % |
| Fusion avec décalage d’origine | 55,621 % |
| Fusion réalignée | 55,579 % |
| Porte réalignée, H1 sans les champs fins | 55,716 % |
| M1 seule, réalignée | 55,635 % |
| M5 seule, réalignée | 55,660 % |

L'écart primaire de la fusion corrigée est **−0,136 point**, IC mensuel [−0,248 ; −0,031], avec 31 543 fenêtres de correction. Brier 0,24568796 contre 0,24564200 (plus bas = meilleur). L’alignement est important pour la mesure, mais ne récupère pas d’avantage de la fusion. L’ancien résultat reste documenté sous son horloge réelle.

Données Bitstamp M1/H1 épinglées ; deux répétitions identiques. Réserve fermée. Rejouer : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONPATH=. timeout 60 python research/token_grammar/latticeclock_h1_959.py /tmp/latticeclock959`.
