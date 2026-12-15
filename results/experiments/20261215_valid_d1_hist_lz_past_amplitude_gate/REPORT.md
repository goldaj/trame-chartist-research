# VALID J+1 — L’amplitude passée freine les mauvaises bascules sans battre TWIN

Les votes des deux familles (histogramme, phrases LZ78) sont inchangés. Sur 730 jours 2018–19, le sélecteur apprend quel expert solliciter selon le sens de TWIN, avec ou sans l’amplitude du jour déjà clos. La règle est figée pour les 731 jours 2020–21. Aucune taille du mouvement futur n’entre dans la décision.

| Sélecteur | Bascule | Réparées / Dégradées | Précision équilibrée | Oracle limité aux bascules |
|---|---:|---:|---:|---:|
| TWIN | 0 | 0 / 0 | **56,32 %** | 56,32 % |
| Selon le sens | 417 | 177 / 240 | 46,78 % | 80,02 % |
| Selon le sens et l’amplitude précédente | 184 | 78 / 106 | 51,99 % | 66,73 % |

La règle avec amplitude ne bascule que dans les deux cellules de faible amplitude. Elle perd **4,33 points** contre TWIN (IC apparié par mois [−7,54 ; −0,88]). Elle réduit le nombre de bascules plutôt que de mieux les choisir : 78/184, soit 42,39 % de réparations brutes, contre 177/417, soit 42,45 % sans amplitude. Ces taux bruts sont descriptifs ; la mesure cible est le score équilibré.

Même si les familles couvrent des erreurs différentes avec les réponses, **l’amplitude connue au moment de ce test n’est pas un bon arbitre**. Le résultat ne préjuge pas d’autres sources et ne touche ni la réserve ni TWIN. [Protocole avant fit](PROTOCOL.md) · [Code](check.py) · [Résultats](metrics.json).
