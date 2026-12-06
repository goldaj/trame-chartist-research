# H1-124 · VOLSEASON : la polarité du volume sur 24 à 168 h n’améliore pas CUT

[Protocole gelé](https://github.com/goldaj/trame-chartist-research/blob/1b3d71dd46487489d3dd9c0fe85655bc0e1b697d/research/s3r_exotic/PROTOCOL_124_VOLSEASON.md) · [Code](../../../research/s3r_exotic/volseason.py) · [Mesures](metrics.json).

Sur 43 800 origines, 2017–21, la cible reste le signe à la prochaine clôture H1 Bitstamp BTC/USD. Les fenêtres des deux longueurs sont disponibles sur 43800 origines ; aucune origine retirée. Test du volume conditionné au sens du déplacement, sans supposer un sens acheteur/vendeur des transactions.

| Variante | Précision équilibrée (%) | Brier |
|---|---:|---:|
| constant | 50,0000 | 0.2498756 |
| cut | 55,7143 | 0.2456420 |
| hour | 55,0115 | 0.2469129 |
| reverse | 55,5950 | 0.2455635 |
| small | 55,5037 | 0.2456408 |
| unit | 55,5649 | 0.2455295 |
| volseason | 55,5405 | 0.2455580 |
| whole | 55,5427 | 0.2455992 |

L'ajout complet cède 0,174 point à CUT (IC apparié 95 % [-0,356 ; 0,011] points). Une année gagnée sur CUT, trois sur poids égaux, deux sur volumes retournés ; critère préfixé non satisfait. Volumes passés et signes disponibles à la clôture actuelle ne donnent pas ici une prédiction supérieure ; cela ne tranche pas sur d'autres sources de données. Rien n'est promu.

`OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.s3r_exotic.volseason --manifest input-manifest.json --out exotic124`. Python 3.12.16, NumPy 2.3.5, CPU. Contrôles de signes, horloge à trou et invariances ; deux répétitions identiques octet pour octet pour métriques et archive privée. Agrégats uniquement. Réserves intactes ; aucune conclusion de rentabilité.
