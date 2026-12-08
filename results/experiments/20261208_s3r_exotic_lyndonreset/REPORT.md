# H1-677 LYNDONRESET : rendre les frontières utilisables ne suffit pas à prévoir le BTC

Le flux strict sans plafond est inerte sur 2017–21 ([H1-675](../20261208_s3r_exotic_lyndonseal/REPORT.md)). Ici, il peut publier un facteur à comparaison stricte, ou vider son suffixe à 32 heures et l'étiqueter « forcé ». On garde aussi la queue non terminée comme contexte, sans inventer sa fin. Les témoins découpent à 16 et 32 heures fixes ou retirent la queue.

| Bras | Direction H+1 équilibrée | Brier |
|---|---:|---:|
| Scellé + queue ouverte | 55,595 % | 0,245599 |
| Scellé sans la queue | 55,661 % | 0,245602 |
| Coupes fixes 16 h | 55,673 % | 0,245590 |
| Coupes fixes 32 h | 55,677 % | 0,245584 |
| Marges seules | 55,662 % | 0,245598 |
| CUT intact | 55,714 % | 0,245642 |

Sur 43 056 origines ajustables (43 800 au total), le suffixe ouvert a une médiane de 12 h et le dernier facteur est forcé dans 5 624 cas. Ajouter la queue change 97 décisions et fait perdre 0,066 point face aux facteurs seuls (IC 95 % apparié [−0,111 ; −0,023]). Écart du bras préspécifié face à CUT : −0,119 point [−0,238 ; −0,003]. Aucune amélioration directionnelle, et le découpage fixe de même plafond a même un Brier plus bas. Ce test n'exclut pas d'autres critères de fermeture dynamique ou une autre représentation de la queue.

[Protocole avant calcul](PROTOCOL.md), [métriques](metrics.json), [outil](../../../research/token_grammar/lyndonreset_h1.py). Rejeu : `python research/token_grammar/lyndonreset_h1.py exotic677/a` avec dépendances projet et BLAS mono-thread. Fixtures de préfixe et futur altéré, test de vidage à 32, deux replays privés exacts. IC mensuels par 2 000 tirages et hachages dans les métriques. G1/G2/CX96 non rejoués dans ce test mécaniste. Aucun accès à la réserve ni marchés.
