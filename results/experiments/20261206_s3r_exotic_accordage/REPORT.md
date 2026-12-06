# H1-143 · ACCORDAGE
**Une perturbation qui paraît globale se réduit à une comparaison au milieu de la fenêtre.** L’arche est linéaire de part et d’autre de sa pointe. Sa différence seconde est donc nulle partout sauf au centre, où elle vaut −4·hauteur/largeur. La réponse entière du token est calculable à partir d'une seule courbure et de la médiane des amplitudes. L'identité a été vérifiée sur chaque fenêtre avant ajustement. Autrement dit, ce candidat ne capte pas une fragilité répartie sur le chemin.

| Version | Précision équilibrée sur 43 800 origines | Brier |
|---|---:|---:|
| CUT seul | 55,7143 % | 0,245641995 |
| CUT + ACCORDAGE | 55,7166 % | 0,245641944 |
| CUT + arche brouillée | 55,6936 % | 0,245642130 |
| CUT + marges simples | 55,6918 % | 0,245641965 |

Le token réagit sur **2 322 heures (5,30 %)** au moins à une des deux fenêtres. Le gain contre CUT est **+0,0023 point** ; IC apparié mensuel 95 % [0,0000 ; +0,0071], borne inférieure corrigée 0 et un seul pli annuel gagnant. Le contraste contre l'arche brouillée passe le critère préfixé, pas ceux contre CUT ni les marges. La permutation conserve l’histogramme de déformation des prix, mais modifie aussi le nombre de différences secondes non nulles ; elle ne permet pas à elle seule une attribution à l’ordre. Aucun candidat promu. Si une perturbation est revisitée, vérifier analytiquement que la statistique répond effectivement sur plusieurs positions avant d’entraîner.

[Protocole avant analyse](../../../research/s3r_exotic/PROTOCOL_143_ACCORDAGE.md) · [Code](../../../research/s3r_exotic/accordage.py) · [Métriques et provenance](metrics.json). Fixtures plates et linéaires, causalité, échelle, extrémités, identité du témoin CUT et rejeu complet passés. Rendements et différences secondes en bps arrondis à dix décimales pour que les seuils d’égalité soient reproductibles. Commande : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.s3r_exotic.accordage --manifest input-manifest.json --out exotic143`. Réserves intactes.
