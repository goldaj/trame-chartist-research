# H1-148 · BISCALE

**La standardisation sort le bispectre de l’inertie, sans améliorer la direction.** Les quatre champs de phase standardisés sur TRAIN changent **2 003 décisions (4,57 %)**, contre une seule sans cette étape. La précision équilibrée passe toutefois de **55,714 % avec CUT** à **55,560 %** (−0,154 point ; IC apparié mensuel 95 % [−0,360 ; +0,048]). Un seul pli annuel gagne contre CUT. Les mêmes canaux, même information, mais budget de pénalisation effectif différent.

| Variante | Précision équilibrée | Décisions changées vs CUT | Brier |
|---|---:|---:|---:|
| CUT seul | 55,714 % | 0 | 0,245642 |
| Bispectre sans standardisation, H1-147 | 55,717 % | 1 | 0,245642 |
| Bispectre standardisé | 55,560 % | 2 003 | 0,245568 |
| Phases brouillées, standardisées | 55,698 % | 529 | 0,245647 |
| Amplitudes seules, standardisées | 55,674 % | 384 | 0,245658 |

Le Brier, qui juge les probabilités et non les décisions, est meilleur en lecture ponctuelle, mais l'intervalle de cette amélioration n'a pas été estimé. Aucune borne directionnelle corrigée ne passe. Les échelles ajustées exclusivement en TRAIN sont publiées ; standardisation bornée identique pour les témoins, aucun balayage du facteur. On a donc répondu au diagnostic de H1-147 sans trouver un nouveau candidat.

[Protocole avant analyse](../../../research/s3r_exotic/PROTOCOL_148_BISCALE.md) · [Code](../../../research/s3r_exotic/biscale.py) · [Mesures](metrics.json). Références CUT et BISPECTRE brutes reproduites au bit près, fixtures de normalisation et causalité passées, double exécution exacte. Commande : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.s3r_exotic.biscale --manifest input-manifest.json --out exotic148`. Réserves intactes.
