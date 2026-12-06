# H1-159 · SHADOWBRIDGE

**Les ponts inclinés de visibilité ajoutent une description, pas une meilleure prévision horaire.** Sur 43 800 origines, **55,710 %** contre **55,714 %** pour CUT. Écart −0,004 point (IC mensuel apparié 95 % [−0,033 ; +0,026]). Les quatre champs ont un rang effectif de quatre; les ponts courts diffèrent du témoin horizontal sur toutes les origines, pourtant seulement 74 décisions changent face à CUT.

| Variante | Précision équilibrée | Brier |
|---|---:|---:|
| CUT gelé, reconstruit | 55,714 % | 0,245642 |
| Ponts inclinés | 55,710 % | 0,245643 |
| Retours décalés circulairement | 55,705 % | 0,245631 |
| Ponts horizontaux | 55,705 % | 0,245641 |
| Champs horaires seuls | 55,011 % | 0,246913 |

Aucun critère corrigé franchi. Le témoin circulaire conserve les retours, pas leur ordre autour de la clôture. Les fixtures séparent deux ordres d'un même ensemble de retours, vérifient l'inversion de signe et l'invariance de la visibilité inclinée à une tendance affine et à une échelle positive. La mutation future conserve tous les champs antérieurs. Replay identique pour les agrégats et sorties privées. Ni réserve ouverte, ni détail par origine publié.

[Protocole avant analyse](../../../research/s3r_exotic/PROTOCOL_159_SHADOWBRIDGE.md) · [Code](../../../research/s3r_exotic/shadowbridge.py) · [Agrégats et empreintes](metrics.json). Commande : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.s3r_exotic.shadowbridge --manifest input-manifest.json --out exotic159`; reconstituer auparavant les prédictions historiques CUT (H1-54).
