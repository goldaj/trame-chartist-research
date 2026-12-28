# Unanimité grossière · qualification du crédit de réparation hors pli J+1

[Protocole avant calcul](PROTOCOL.md) · [Code](run.py) · [Agrégats](metrics.json) · [Unanimité initiale](../20261228_world_coarse_dominance_union/REPORT.md).

**Le crédit de la règle n'est pas détecté sur les données antérieures.** Les trois têtes sont ajustées sur la première moitié chronologique de TRAIN, leurs désaccords simultanés sont évalués dans la seconde moitié sans connaissance préalable de ses labels. Les portes restent gelées pendant le DEV, même si les têtes sont réajustées sur tout TRAIN. L'évaluation reprend les mêmes 8 fenêtres et cohortes multi-actifs Bitstamp 2018–21. 136 évaluations dont 104 replays et 32 portes nouvelles (12 bras + unanimité × 8). Toutes les 96 BA de base et les 8 BA d'unanimité retrouvent exactement les résultats antérieurs.

| Actif / fenêtre | Cas unanimité en B | COUNT BA | UNANIMITY | GATE-POOL | GATE-SIGN | GATE-COUNT | GATE-SIGN-LAG |
|---|---:|---:|---:|---:|---:|---:|---:|
| BTC 2019 | 29 | 51,968 % | 52,102 % | 51,968 % | 51,968 % | 51,968 % | 52,733 % |
| BTC 2020–21 | 15 | 59,011 % | 60,524 % | 59,011 % | 59,011 % | 59,011 % | 59,011 % |
| ETH 2019 | 30 | 53,396 % | 55,922 % | 53,396 % | 53,092 % | 53,396 % | 53,396 % |
| ETH 2020–21 | 32 | 55,506 % | 56,612 % | 56,612 % | 55,549 % | 54,774 % | 55,935 % |
| XRP 2019 | 4 | 56,689 % | 57,941 % | 56,689 % | 56,689 % | 56,689 % | 56,689 % |
| XRP 2020–21 | 14 | 57,029 % | 56,342 % | 56,342 % | 56,508 % | 57,029 % | 56,098 % |
| LTC 2019 | 12 | 54,332 % | 54,392 % | 54,332 % | 54,332 % | 54,332 % | 54,332 % |
| LTC 2020–21 | 23 | 51,533 % | 51,663 % | 51,533 % | 51,533 % | 51,533 % | 51,533 % |

BTC 2020/21 : 15 désaccords unanimes dans B (348 jours de calibration), aucune cellule admissible au crédit positif pour les quatre portes. Toutes reproduisent COUNT 59,011 % sur les 731 jours DEV. La règle sans porte affiche 60,524 %, mais la capacité à détecter son intérêt avant le DEV n'est pas démontrée. BTC 2019 : seule porte décalée retient 13 retournements (8R5H), borne −0,321 pp contre COUNT. ETH 2020/21 : POOL reproduit l'unanimité (42R32H), borne −0,399 pp ; le conditionnement par signe, code COUNT et signe retardé ne confirme rien. XRP 2020/21 : portes actives défavorables. **23 des 32 portes ne modifient aucune décision, aucune des 32 ne donne de borne strictement positive vs COUNT.** La faible disponibilité de B limite la détectabilité ; aucun choix de seuil a posteriori.

Contrôles : 16 807 fixtures (6 000 ROB/COARSE distinctes), 16 SHA, séparation A/B et DEV, retournements toujours sous-ensemble des désaccords conjoints. Deux sorties exactement identiques SHA-256 `60dc84b5d018effc631339dc87f40b8157a63689546651116527abee5223bb47`. Les métriques ne publient que des agrégats, pas de paramètres de portes, vecteurs ni prix. Ce diagnostic ne réfute pas tout sélecteur causal possible, ne valide pas 60 % et ne justifie pas un réajustement sur le DEV. Réserve fermée.
