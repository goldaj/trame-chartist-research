# H1-498 SEAMWORD — séparer les sauts intérieurs et les coutures de quatre heures

Les sauts fermeture–ouverture pèsent en moyenne **8,13 %** du chemin absolu des 16 bougies. Les trois coutures de blocs de quatre heures en représentent **1,62 %** en moyenne (environ un cinquième de la masse moyenne des sauts). Décaler les coutures d'une heure change les proportions dans **99,95 %** des fenêtres. L'expérience porte sur 43 800 origines Bitstamp H+1 (2017–21 ; 43 056 ajustables), à cible identique.

| Variante | Exactitude équilibrée | Brier | Changements vs CUT |
|---|---:|---:|---:|
| CUT | 55,714 % | 0,245642 | 0 |
| Coupure intérieure / extérieure | 55,613 % | 0,245620 | 469 |
| Coutures décalées | 55,611 % | 0,245620 | 470 |
| Coutures extérieures seules (+ marges) | 55,608 % | 0,245621 | 467 |
| Marges seules | 55,604 % | 0,245621 | 467 |

Écart face à CUT : −0,101 point, IC mensuel à 95 % [−0,189 ; −0,018]. Face aux coutures décalées, +0,002 point [−0,009 ; +0,016]. La baisse du Brier est descriptive et n'établit pas d'intérêt propre au découpage. Les traits intérieurs sont exactement « total − extérieur ». Ils n'ajoutent aucune information une fois le total et l'extérieur fournis ; le Ridge change néanmoins ses probabilités jusqu'à 0,00149 à cause de cette représentation redondante. Aucun changement de cible ; le prochain symbole n'est pas évalué.

[Protocole](PROTOCOL.md), [statistiques et empreintes](metrics.json), [code](../../../research/token_grammar/seamword_h1.py). Conservation algébrique du trajet, fixture avec mêmes marges et couture déplacée, causalité. Deux exécutions identiques à l'octet pour agrégats et vecteurs locaux. Réserve fermée.

```sh
PYTHONPATH=$PWD/deps:$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 \
  python research/token_grammar/seamword_h1.py exotic498/a
```
