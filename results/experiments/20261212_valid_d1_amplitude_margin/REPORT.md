# VALID — La perte de direction se concentre près du seuil de TWIN

[Protocole avant analyse](PROTOCOL.md) · [Code](check.py). Rejeu inchangé des quatre scores publiés sur 1 826 jours. Marge calculée uniquement avec la probabilité et le seuil du repère, connus à l'origine. Contributions en points à la BA **de la cohorte entière** ; classe réelle utilisée uniquement après coup pour calculer la métrique.

| Marge TWIN (pts de probabilité) | Cas | Grands mouvements : erreurs réparées / ajoutées | Δ BA grand (IC95 % par mois) | Δ BA petit | Δ BA témoin tourné |
|---|---:|---:|---:|---:|---:|
| [0 ; 1) | 478 | 53 / 87 | −1,848 [−3,106 ; −0,617] | −0,178 | −1,390 |
| [1 ; 2,5) | 596 | 6 / 6 | +0,025 [−0,260 ; +0,319] | −0,483 | +0,169 |
| [2,5 ; 5) | 607 | 0 / 0 | 0 (aucun changement) | −0,288 | 0 |
| ≥5 | 145 | 0 / 0 | 0 (aucun changement) | 0 | 0 |

**140 des 152** changements du primaire (92,1 %) concernent **478/1 826** origines (26,2 %). Dans cette bande, 28 non-hausses et 25 hausses sont corrigées, contre 42 et 45 dégradées. Hors de cette bande, six réparations et six dégradations, toutes dans la bande suivante. Ce contraste n'autorise aucun filtre déployable : l'expérience ne découvre pas une zone où pondérer les grands mouvements améliore la direction de façon crédible. Contre-exemple à une généralisation : la pondération inverse modifie encore 12 décisions dans la bande [2,5 ; 5) et n'y gagne pas non plus.

Le script contrôle la somme des contributions (−1,822 / −0,949 / −1,220 pts) et imprime les comptes par classe. Rejeu selon le [rapport source](../20261212_d1_amplitude_training_weight/REPORT.md), avec `twin_input.py` de la reconstruction épinglée. Aucun nouvel ajustement, aucune donnée individuelle, aucune réserve. Pour un prochain test, rapporter les marges causales avant d'attribuer une baisse à un retournement de régime.