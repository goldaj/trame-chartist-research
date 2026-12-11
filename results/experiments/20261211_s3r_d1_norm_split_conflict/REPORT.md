# D1-1050 — Première divergence entre deux pertes de reconstruction

Précontrôle UTC et deux rejeux identiques. **267 clôtures**, dont 97 fenêtres disjointes au pas maximal ; 142 et 125 selon le sens du désaccord. 186 clôtures en TRAIN principal : contrairement au motif précédent on dispose d’un soutien suffisant pour l’ajustement prévu.

| Bras sur 1 826 jours | Précision équilibrée |
|---|---:|
| TWIN | 54,521 % |
| Désaccord signé, global | 53,817 % |
| Désaccord masqué, mêmes durée et coûts | 53,817 % |
| Durée, global | 53,775 % |
| Premier accord améliorant les pertes, global | 53,825 % |
| Désaccord signé, aux seules clôtures | 53,597 % |
| Durée, aux seules clôtures | 53,699 % |

Écart global à TWIN −0,703 point, IC par mois [−1,835 ; +0,455] point. Avec TRAIN court, le désaccord recule à 53,216 %, avec 2012 à 53,775 %. L’écart signé ne dépasse pas le masquage et le routeur n’apporte pas de gain. Même canon que H1-1150.

Reproduction : `PYTHONPATH=. MKL_NUM_THREADS=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 python research/token_grammar/norm_split_conflict_d1_1050.py sortie`. Réserve fermée.
