# D1-1055 — Deux voies cessent de partager une loi XOR

Précontrôle UTC et deux relectures identiques. **636 clôtures** dont 164 fenêtres disjointes au pas maximal. Le surcoût commun vaut une erreur sur 589 (92,6 %), deux sur 47 (7,4 %). TRAIN principal : 487 clôtures.

| Bras sur 1 826 jours | Précision équilibrée |
|---|---:|
| TWIN | 54,521 % |
| Trois retards, global | 54,029 % |
| Surcoût et profondeur masqués, global | 54,037 % |
| Deux retards, global | 54,080 % |
| Trois retards, aux clôtures | 55,029 % |
| Histogramme ou durée, aux clôtures | 54,749 % |
| Surcoût et profondeur masqués, aux clôtures | 54,758 % |

Le candidat principal global perd 0,492 point face à TWIN (IC par mois [−1,749 ; +0,719] point). Le routeur local donne **+0,508 point brut** et +0,271 point brut sur le routeur masqué. C’est le second mode préenregistré sur cette cohorte exploratoire, pas un gain confirmé. Auditer les changements appariés, les années et les comparaisons multiples avant tout autre ajustement. Même canon que H1-1155.

Reproduction : `PYTHONPATH=. MKL_NUM_THREADS=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 python research/token_grammar/binary_feedback_split_d1_1055.py sortie`. Réserve fermée.
