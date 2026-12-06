# H1-126 · PACKET : les détails multirésolution ne battent pas CUT

[Protocole gelé](https://github.com/goldaj/trame-chartist-research/blob/f5e35d9b367b92097338cca14cd0137db6c650e1/research/s3r_exotic/PROTOCOL_126_PACKET.md) · [Code](../../../research/s3r_exotic/packet.py) · [Mesures](metrics.json).

Sur 43 800 origines, 2017–21, la cible reste le signe à la prochaine clôture H1 Bitstamp BTC/USD. Les 60 incréments M1 sont disponibles et alignés sur 43800 origines ; aucune origine retirée. Les champs mesurent des différences entre moitiés de blocs de minutes, rapportées à la variation totale.

| Variante | Précision équilibrée (%) | Brier |
|---|---:|---:|
| absolute | 55,6601 | 0.2456560 |
| constant | 50,0000 | 0.2498756 |
| cut | 55,7143 | 0.2456420 |
| hour | 55,0115 | 0.2469129 |
| packet | 55,6572 | 0.2456381 |
| perm | 55,6098 | 0.2456149 |
| small | 55,6779 | 0.2456251 |
| whole | 55,5427 | 0.2455992 |

L'ajout complet cède 0,057 point à CUT (IC apparié 95 % [-0,153 ; 0,040], points). Quatre années gagnées sur la permutation, mais une seule sur CUT. Les termes signés ne battent pas l'énergie seule et le bras frugal reste sous la référence. Aucun critère global de promotion.

`OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.s3r_exotic.packet --manifest input-manifest.json --out exotic126`. Python 3.12.16, NumPy 2.3.5, CPU. Contrôles de détail Haar, conservation du retour total, minute manquante et invariances ; deux répétitions identiques octet pour octet pour métriques et archive privée. Agrégats uniquement. Réserves intactes, aucune conclusion de rentabilité.
