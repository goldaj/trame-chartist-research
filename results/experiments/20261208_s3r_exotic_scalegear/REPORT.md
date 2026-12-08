# H1-683 SCALEGEAR : le jour complet choisit les coupes, sans battre CUT

L'amplitude du dernier jour disponible avant la fenêtre, comparée aux sept jours précédents, fixe le découpage des 16 heures **avant la première clôture lue**. Les phases rapides coupent à deux heures, les lentes à huit heures, les autres à quatre. Les contrôles inversent la règle, retardent la décision d'un jour ou fixent la durée.

| Bras | Direction H+1 équilibrée | Brier |
|---|---:|---:|
| Durée commandée par le jour | 55,705 % | 0,245572 |
| Règle inversée | 55,698 % | 0,245581 |
| Jour précédent | 55,665 % | 0,245607 |
| Coupes fixes 2 h / 4 h / 8 h | 55,672 / 55,700 / 55,592 % | 0,245535 / 0,245567 / 0,245564 |
| Marges seules | 55,718 % | 0,245616 |
| CUT intact | 55,714 % | 0,245642 |

Sur 43 056 fenêtres ajustables, les longueurs 2/4/8 h sont choisies 13 776 / 16 556 / 12 724 fois. Retarder le régime d'un jour change 26 424 longueurs (61,4 %) et 944 décisions. Le bras dynamique est à −0,009 point face à CUT, IC 95 % [−0,137 ; +0,118]. Son avantage de +0,040 point face au jour retardé est compatible avec zéro [−0,095 ; +0,171]. Les marges seules font légèrement mieux en direction, et le découpage fixe de deux heures a le meilleur Brier. L'adaptation ne donne donc pas de gain établi.

[Protocole avant calcul](PROTOCOL.md), [métriques](metrics.json), [outil](../../../research/token_grammar/scalegear_h1.py). Rejeu : `python research/token_grammar/scalegear_h1.py exotic683/a` avec dépendances projet et BLAS mono-thread. Fixtures de coupure UTC, partition et futur modifié, deux replays privés exacts. IC mensuels par 2 000 tirages et hachages dans les métriques. G1/G2/CX96 non rejoués, CUT apparié. Aucun accès aux réserves ni marchés.
