# H1-396 BLOCKMIN — les segments cessent de s'écraser, pas de gain établi

[Protocole](../../../research/s3r_exotic/PROTOCOL_396_BLOCKMIN.md) · [Code](../../../research/token_grammar/blockmin_h1.py) · [Mesures](metrics.json)

| Bras | Ensemble, repli CUT | 10 655 origines ajustables |
|---|---:|---:|
| CUT | 55,7143 % | 56,9269 % |
| Frontières blocs, clôtures M1 | 55,7269 % | 56,9761 % |
| Horloge M1 fixe, durée totale appariée | 55,7209 % | 56,9547 % |
| Frontières blocs, clôtures H1 | 55,7197 % | 56,9473 % |
| Durées seules | 55,7176 % | 56,9383 % |

Avec deux minutes de marge aux frontières, **0** fragment aplati sur **31 965**, contre **7 877** à la résolution H1 ; la couverture ne change pas (11 878 origines éligibles). Le bras minute change 43 décisions et atteint +0,0126 point face à CUT (IC95 mensuel [−0,0128 ; +0,0363]), +0,0060 point face à la durée appariée (IC95 [−0,0174 ; +0,0294]). Brier 0,245646 contre 0,245642 ; pas de gain établi. Les scores du sous-ensemble ne sont pas un progrès face au repère global.

Empreintes M1 vérifiées, causalité (dont délai de deux minutes), deux relectures CPU identiques. Aucun fit sur une réserve ni nouvel appel. Ne pas rechoisir le mappage ou le délai sur ces scores ; alterner la piste en recherche.
