# H1-327 TRISCOPE : un token à trois échelles

[Protocole fixé avant le calcul](../../../research/s3r_exotic/PROTOCOL_327_TRISCOPE.md) · [Code commun](../../../research/token_grammar/triscope.py) · [Mesures](metrics.json)

## Hypothèse
Les mouvements à trois échelles peuvent être complémentaires pour la direction BTC suivante. Un token vectoriel par origine assemble quatre ratios par échelle : déplacement net/variation, rang de la clôture dans la trajectoire, répétition du signe et part du plus grand mouvement. Les ratios évitent de dépendre du niveau nominal du BTC. La fusion peut révéler un désaccord entre échelles, mais la répétition de signaux déjà résumés à l’horizon principal peut ajouter surtout du bruit.

## Test
M1 (30 rendements achevés jusqu’à t−2 min), H1 (6 rendements) et D1 UTC (7 rendements de jours clos). Uniquement des clôtures connues à l’origine et aucun prix futur dans les descripteurs. Comparaison à CUT, sur les mêmes 43 800 origines avant 2022 ; 43 056 ajustables. Ajustement résiduel mensuel sur passé uniquement, embargo 20 pas, mêmes masques et retour exact à CUT hors couverture d’ajustement. Intervalles par bootstrap mensuel apparié, correction des comparaisons multiples pour le seuil de décision. Aucun accès à la réserve 2022–2026. Deux exécutions indépendantes ont produit les mêmes fichiers de mesures et de prédictions locales, octet pour octet.

## Direction suivante (exactitude équilibrée)
| Variante | Score | Brier | Décisions modifiées vs CUT |
|---|---:|---:|---:|
| base | 55,714 % | 0.2456420 | 0 |
| fine | 55,650 % | 0.2456212 | 698 |
| native | 55,688 % | 0.2456292 | 535 |
| coarse | 55,667 % | 0.2455434 | 1410 |
| fine_native | 55,606 % | 0.2456120 | 788 |
| fine_coarse | 55,692 % | 0.2455218 | 1640 |
| native_coarse | 55,664 % | 0.2455239 | 1492 |
| concat | 55,720 % | 0.2455056 | 1691 |
| cross | 55,676 % | 0.2455145 | 1803 |
| duplicated | 55,720 % | 0.2455056 | 1691 |

La fusion simple vaut 55,720 % contre 55,714 % pour CUT, avec IC 95 % apparié non corrigé du delta : −0,164 à +0,178 point. Aucun gain robuste des trois échelles ; le témoin artificiellement élargi donne exactement les mêmes décisions que la fusion simple. Brier de la fusion légèrement inférieur à celui de CUT (des probabilités un peu mieux notées, sans gain directionnel démontré). Pas de promotion. Ceci teste la géométrie des clôtures, pas les mèches ni le volume. Une suite possible est de décrire le désaccord des échelles avec des rapports de mèches/volume ou d’enrichir une fenêtre H4 glissante construite sur heures closes ; conserver les témoins identiques. Les autres familles exotiques restent au programme.

## Reproduction
Depuis la racine, avec les archives et la prédiction de référence décrites dans le protocole :
```sh
PYTHONPATH="$PWD/deps:$PWD" OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.token_grammar.triscope --track h1 --out out/h1-327
```
Seuls les agrégats sont publiés ; prix et prédictions par observation restent locaux.
