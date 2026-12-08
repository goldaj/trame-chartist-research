# D1-411 CREDITCROWD — crédit bancaire et positionnement à levier

Le croisement de deux sources déjà horodatées associe le resserrement net des enquêtes Fed et la variation hebdomadaire du positionnement à levier sur les contrats CME. L'intersection est disponible pour 1 076 des 1 826 jours ; 602 sont ajustables avec l'historique exigé, représentant **8 éditions crédit et 90 rapports CFTC**. Les deux âges sont toujours présents dans les témoins, hors TWIN. Chaque régime de crédit pèse autant à l’ajustement, indépendamment de sa durée.

| Variante | Exactitude équilibrée | Brier | Changements vs TWIN |
|---|---:|---:|---:|
| TWIN | 54,521 % | 0,247736 | 0 |
| Interaction crédit × positions | 54,512 % | 0,247564 | 56 |
| Fusion additive | 54,512 % | 0,247564 | 56 |
| Crédit (+ âges) | 54,571 % | 0,247554 | 55 |
| Positions (+ âges) | 54,580 % | 0,247734 | 21 |
| Éditions décalées | 54,529 % | 0,247622 | 51 |
| Âges seuls | 54,707 % | 0,247724 | 19 |

L'interaction ne change **aucune décision** de la fusion additive (écart maximal de probabilité 0,000145). Son écart avec TWIN est de −0,008 point, IC par mois à 95 % [−0,938 ; +0,816], et par blocs crédit [−0,611 ; +0,519]. Les vingt blocs de la sensibilité incluent des portions sans ajustement : seulement huit éditions fournissent une différence d'exposition. Les gains apparents de Brier n'établissent ni gain d'exactitude ni effet d'interaction. Les décalages prudents des sources sont conservés sans prétendre reconstituer la minute effective de publication.

[Protocole](PROTOCOL.md), [statistiques et empreintes](metrics.json), [code](../../../research/token_grammar/creditcrowd_d1.py). Tests : horloge, mutation de valeurs non encore publiées et de labels hors entraînement. Deux exécutions identiques à l'octet pour agrégats et vecteurs locaux. Réserve fermée.

```sh
PYTHONPATH=$PWD/deps:$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 \
  python research/token_grammar/creditcrowd_d1.py daily411/a
```
