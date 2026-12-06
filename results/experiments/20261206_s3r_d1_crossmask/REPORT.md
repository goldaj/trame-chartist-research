# D1-52 · CROSSMASK : la dégradation est reproduite par le masque seul

[Protocole gelé](https://github.com/goldaj/trame-chartist-research/blob/5cf71b0f8ce1faf5500111089888e23c90e5d41a/research/s3r_d1/PROTOCOL_52_CROSSMASK_D1.md) · [Code](../../../research/s3r_d1/crossmask.py) · [Mesures](metrics.json).

Sur les mêmes 1 826 clôtures cibles 2017–21, TWIN est à **54,52 %**, TWIN + le seul masque de présence à **52,30 %**, et TWIN + masque + résumés H1 à **52,35 %**, égalité bit à bit avec D1-51. Effets appariés avec IC simultanés par correction de Bonferroni et blocs mensuels :

| Contraste | Écart (points) | IC corrigé (points) |
|---|---:|---:|
| Masque seul − TWIN | −2,22 | [−4,24 ; −0,19] |
| Transfert complet − masque seul | +0,05 | [−0,15 ; +0,26] |
| Transfert sur TRAIN disponible − TWIN sur le même TRAIN | +0,10 | [0,00 ; +0,30] |

Le masque reproduit à lui seul la baisse totale. Ajouter le signal horaire au-delà du masque ne démontre ni gain ni dégradation dans la comparaison appariée. Restreindre TRAIN conserve 1 064 à 2 523 jours suivant le pli ; à TRAIN restreint identique, la variation est faible et la borne touche zéro. Même seuil appris sur TRAIN complet pour tous les bras ; les deux jours sans contexte reçoivent le repli prévu. Rien n'est promu et le diagnostic ne généralise pas à un autre transfert.

Commande : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.s3r_d1.crossmask --out daily52`. Requiert D1-51 privé (empreinte dans le JSON). Python 3.12.16, NumPy 2.3.5, CPU. Contrôles de repli, cibles hors TRAIN et jointure temporelle ; deux répétitions identiques octet pour octet. Agrégats uniquement. Réserves intactes et aucune action de trading.
