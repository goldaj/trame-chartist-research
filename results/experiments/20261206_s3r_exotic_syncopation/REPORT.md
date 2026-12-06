# H1-150 · SYNCOPATION

Premier test musical à l'heure : une forte variation à contretemps compte comme syncope si elle est suivie d’un temps théoriquement plus fort sans accent observé. Sur 43 800 origines, **55,668 % contre 55,714 %** pour CUT (−0,046 point, IC apparié mensuel 95 % [−0,103 ; +0,009]). Aucun des cinq plis annuels ne bat CUT. Le témoin qui décale les impulsions donne 55,730 %, légèrement mieux et sans que cela autorise une promotion.

| Variante | Précision équilibrée | Décisions changées | Brier |
|---|---:|---:|---:|
| CUT seul | 55,714 % | 0 | 0,245642 |
| Syncopes sur mesures à 3 et 4 temps | 55,668 % | 190 | 0,245632 |
| Grille métrique décalée | 55,623 % | 270 | 0,245640 |
| Impulsions décalées, même grille | 55,730 % | 237 | 0,245643 |
| Accents sur les temps les plus forts | 55,672 % | 534 | 0,245656 |

Au moins une syncope existe sur **42 327 fenêtres (96,6 %)** avec l’une ou l’autre grille. Le token réagit donc couramment, mais le seuil du décodeur ne bascule que dans 0,43 % des cas. Les six champs ont un rang effectif de six dans le premier TRAIN. L'analogie n'est pas une preuve de périodicité ; cette version ne regarde jamais un battement après l’origine. Le résultat ne couvre pas le cas de deux rythmes observés simultanément dans des grandeurs différentes, comme le prix et l’activité.

[Protocole avant analyse](../../../research/s3r_exotic/PROTOCOL_150_SYNCOPATION.md) · [Code](../../../research/s3r_exotic/syncopation.py) · [Agrégats](metrics.json). Fixtures phrase transposée, silence, causalité et échelle passées ; CUT reproduit au bit près, replay exact. Commande : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.s3r_exotic.syncopation --manifest input-manifest.json --out exotic150`. Réserves intactes.
