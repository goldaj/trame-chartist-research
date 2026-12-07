# H1-298 PRISMFIELD : 128 champs harmoniques contre 16 et une fausse largeur

[Protocole](../../../research/s3r_exotic/PROTOCOL_298_PRISMFIELD.md) gelé à `43681e7145734ca9a92cdd529d8da1beb1d93d78`. Projeter les 32 derniers rendements normalisés sur 8 ou 64 directions fixes, puis encodage sinus/cosinus ; la largeur ne change pas les données sources. Même référence gelée et embargo de 20 h. 43 800 origines Bitstamp 2017–21 ; 43 056 avec calibrage éligible.

| Bras | Direction équilibrée | Brier | Changements vs CUT | Matrice des champs |
|---|---:|---:|---:|---:|
| CUT | 55,714 % | 0,245642 | 0 | – |
| 128 vrais champs | 55,646 % | 0,245567 | 449 | 44,85 Mo |
| 16 champs | 55,594 % | 0,245574 | 730 | 5,61 Mo |
| 16 dupliqués en 128 | 55,594 % | 0,245574 | 730 | 44,85 Mo |

La duplication conserve le noyau : aucune décision différente et au maximum 2,22×10⁻¹⁶ d'écart de probabilité. La vraie largeur améliore le petit témoin de +0,051 point descriptif, IC95 % apparié [−0,042 ; +0,142]. Elle n'améliore pas CUT en direction (−0,069 point, IC95 % [−0,170 ; +0,039]). Le Brier légèrement meilleur ne constitue pas un gain qualifié de direction. Les témoins étroits et dupliqués ne sont pas indépendants.

`python -m research.s3r_exotic.prismfield_h1_298 --out exotic298` ; deux replays CPU identiques. Fixtures de norme, duplication, échelle, dépendance au passé et trou. Aucun vecteur individuel publié ni réserve ouverte.
