# H1-675 LYNDONSEAL : depuis 2012, le découpage continu ne ferme rien de nouveau en 2017–21

Une lecture [Duval](https://www.sciencedirect.com/science/article/pii/0196677483900172) de fenêtre close et un flux qui garantit ses frontières sans réécriture sont deux objets différents. Sur un flux, on ne publie qu'à la comparaison stricte, à l'heure où elle devient observable et non à la fin physique du facteur. Avec les corps ternaires Bitstamp alimentés en continu dès 2012, le dernier scellement strict a lieu le **5 mars 2016 à 01 h UTC**. Un deuxième parseur, par lot mais n'acceptant lui aussi que les arrêts stricts, reproduit exactement les 15 émissions sur toute la source et leur horloge. Le suffixe ouvert atteint 51 077 heures ; aucun facteur nouvellement scellé sur les 43 800 origines de 2017–21. C'est un résultat pour ce flux, ce départ et ce certificat suffisant, pas une impossibilité universelle.

| Mesure en 2017–21 | Flux strict sans plafond | Flux avec vidage explicite à 32 h |
|---|---:|---:|
| Origines avec émission | 0 | 3 109 (7,1 %) |
| Facteurs strictement scellés dans le régime correspondant | 0 | 2 622 |
| Facteurs forcés | 0 | 1 370, sur 828 origines |
| Origines avec fin de facteur publiée dans les 16 h récentes | 0 | 27 360 (62,5 %) |
| Suffixe ouvert, médiane / p90 / max | 29 153,5 / 46 697,1 / 51 077 h | 12 / 27 / 31 h |

Le plafond produit une **autre grammaire**, pas un calcul plus rapide de la grammaire intacte. Ses scellements dits stricts le sont depuis la dernière réinitialisation. Hors vidages, la confirmation arrive 2 h après la fin au médian, 5 h au p90 (plus l'heure de garde séparée). Les lectures locales trouvent de 1 à 13 facteurs par fenêtre ; les anciens tests locaux restent valides, mais leurs fins ne constituent pas des émissions persistantes.

Sur 383 760 extensions synthétiques, zéro frontière certifiée modifiée et 320 598 changements si l'on publie naïvement toutes les fins visibles. `000` devient un seul facteur dans `0001`. Recommandation : écarter ce flux illimité comme candidat directionnel, comparer seulement une variante à réinitialisations assumées et queue ouverte à des fenêtres strictement comparables. Pas de score BTC.

[Protocole avant analyse](PROTOCOL.md), [métriques](metrics.json), [outil](../../../research/token_grammar/lyndonseal_h1.py). Rejeu : `python research/token_grammar/lyndonseal_h1.py` avec dépendances projet et BLAS mono-thread. Seul le membre des horodatages du fichier de référence est lu. Deux sorties exactes, vérification additionnelle indépendante du parseur par lot, aucun label ni accès aux réserves ou marchés.
