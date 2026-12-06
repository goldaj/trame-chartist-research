# H1-151 · POLYRHYTHM

Les accélérations du volume tombent plus souvent **avant** les grands mouvements qu'après, dans cette représentation : **107 086** coïncidences à −1/−2h contre **79 697** à +1/+2h. Ces comptes couvrent des fenêtres qui se recouvrent, dépendent du choix des accents et ne démontrent ni causalité, ni signal disponible pour l'heure qui suit. Le test pertinent sur la cible H1 atteint **55,65 % contre 55,71 %** pour CUT (−0,063 point ; IC apparié mensuel 95 % [−0,144 ; +0,020]).

| Variante | Précision équilibrée | Décisions changées | Brier |
|---|---:|---:|---:|
| CUT seul | 55,714 % | 0 | 0,245642 |
| Accélérations de volume au voisinage des fortes variations de prix | 55,651 % | 332 | 0,245638 |
| Même activité, rythme tourné dans le passé | 55,631 % | 304 | 0,245637 |
| Accents sur les volumes élevés plutôt que sur leurs hausses | 55,619 % | 630 | 0,245611 |

Il y a au moins un rapprochement sur **43 543 des 43 800 origines**. Les trois extensions ont un rang effectif centré de quatre. Le rythme candidat fait légèrement mieux que les deux témoins en direction brute, mais pas de manière établie, et demeure sous CUT. La version volume brut normalise par le maximum de la fenêtre avant arrondi pour préserver les égalités d'échelle ; l'ordre ne lit aucune heure future. La fixture montre bien que le token distingue avance et retard à mêmes intensités. Les trois premiers essais musicaux (D1 accentuation, H1 syncopes, H1 prix-volume) ne donnent pas de gain directionnel robuste dans ces versions.

[Protocole avant analyse](../../../research/s3r_exotic/PROTOCOL_151_POLYRHYTHM.md) · [Code](../../../research/s3r_exotic/polyrhythm.py) · [Agrégats](metrics.json). Fixtures causalité, échelle, rythme et silence passées ; CUT reproduit au bit près et replay exact. Commande : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.s3r_exotic.polyrhythm --manifest input-manifest.json --out exotic151`. Réserves intactes.
