# D1-251 TRISCOPE : un token à trois échelles

[Protocole fixé avant le calcul](../../../research/s3r_d1/PROTOCOL_251_TRISCOPE.md) · [Code commun](../../../research/token_grammar/triscope.py) · [Mesures](metrics.json)

## Hypothèse
Les mouvements à trois échelles peuvent être complémentaires pour la direction BTC suivante. Un token vectoriel par origine assemble quatre ratios par échelle : déplacement net/variation, rang de la clôture dans la trajectoire, répétition du signe et part du plus grand mouvement. Les ratios évitent de dépendre du niveau nominal du BTC. La fusion peut révéler un désaccord entre échelles, mais la répétition de signaux déjà résumés à l’horizon principal peut ajouter surtout du bruit.

## Test
H1 (24 rendements), D1 (7 rendements) et W1 UTC (4 semaines closes le lundi à 00 h UTC). Uniquement des clôtures connues à l’origine et aucun prix futur dans les descripteurs. Comparaison à TWIN, sur les mêmes 1 826 origines avant 2022 ; 1 706 ajustables. Ajustement résiduel mensuel sur passé uniquement, embargo 20 pas, mêmes masques et retour exact à TWIN hors couverture d’ajustement. Intervalles par bootstrap mensuel apparié, correction des comparaisons multiples pour le seuil de décision. Aucun accès à la réserve 2022–2026. Deux exécutions indépendantes ont produit les mêmes fichiers de mesures et de prédictions locales, octet pour octet.

## Direction suivante (exactitude équilibrée)
| Variante | Score | Brier | Décisions modifiées vs TWIN |
|---|---:|---:|---:|
| base | 54,521 % | 0.2477358 | 0 |
| fine | 53,622 % | 0.2474356 | 189 |
| native | 53,563 % | 0.2478707 | 147 |
| coarse | 54,139 % | 0.2477524 | 238 |
| fine_native | 53,817 % | 0.2477019 | 223 |
| fine_coarse | 54,224 % | 0.2473971 | 208 |
| native_coarse | 53,546 % | 0.2478963 | 255 |
| concat | 53,817 % | 0.2477426 | 250 |
| cross | 53,911 % | 0.2475047 | 312 |
| duplicated | 53,817 % | 0.2477426 | 250 |

La fusion simple vaut 53,817 % contre 54,521 % pour TWIN, avec IC 95 % apparié non corrigé du delta : −2,369 à +1,006 points. Aucun gain robuste des trois échelles ; le témoin artificiellement élargi donne exactement les mêmes décisions que la fusion simple. Le meilleur ajout directionnel est H1 + W1, à 54,224 %, encore sous TWIN. Il améliore le Brier brut mais pas la direction. Pas de promotion. Ceci teste la géométrie des clôtures, pas les mèches ni le volume. Une suite possible est de décrire le désaccord des échelles avec des rapports de mèches/volume ou d’enrichir une fenêtre H4 glissante construite sur heures closes ; conserver les témoins identiques. Les autres familles exotiques restent au programme.

## Reproduction
Depuis la racine, avec les archives et la prédiction de référence décrites dans le protocole :
```sh
PYTHONPATH="$PWD/deps:$PWD" OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.token_grammar.triscope --track d1 --out out/d1-251
```
Seuls les agrégats sont publiés ; prix et prédictions par observation restent locaux.
