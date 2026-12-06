# H1-131 · PREDICTIVEGRAM : les transitions locales n’améliorent pas CUT

[Protocole gelé](https://github.com/goldaj/trame-chartist-research/blob/c65a7206cf3525cb2470ae3e74de83cc1ba17214/research/s3r_exotic/PROTOCOL_131_PREDICTIVEGRAM.md) · [Code](../../../research/s3r_exotic/predictivegram.py) · [Mesures](metrics.json).

Sur les mêmes 43 800 origines 2017–21, la cible reste le signe à la prochaine clôture H1 BTC/USD. Les 60 incréments M1 sont disponibles sur 43800 origines ; aucune origine retirée. Le modèle grammatical local utilise déjà les minutes connues pour résumer la dernière heure ; la cible est inchangée et distincte de ces transitions.

| Variante | Précision équilibrée (%) | Brier |
|---|---:|---:|
| bag | 55,6755 | 0.2456443 |
| constant | 50,0000 | 0.2498756 |
| cut | 55,7143 | 0.2456420 |
| hour | 55,0115 | 0.2469129 |
| perm | 55,6912 | 0.2456565 |
| predictivegram | 55,5616 | 0.2456388 |
| small | 55,7033 | 0.2456304 |
| whole | 55,5427 | 0.2455992 |

L'ajout complet cède 0,153 point à CUT (IC apparié 95 % [-0,288 ; -0,017], points). Le résumé des fréquences seules et les symboles permutés font mieux. Ordre 1 seul est plus proche de CUT, sans le dépasser. Aucune attribution selon les critères préfixés.

`OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.s3r_exotic.predictivegram --manifest input-manifest.json --out exotic131`. Python 3.12.16, NumPy 2.3.5, CPU. Contrôles de compte, permutation, unité et futur. Première attente de fixture corrigée avant lecture des données : si le dernier couple n'a aucun successeur connu, les pseudocomptes seuls donnent une distribution uniforme. Deux répétitions identiques octet pour octet. Agrégats uniquement. Réserves intactes et aucune action de trading.
