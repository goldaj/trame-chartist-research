# J+1 · L’état transmis ne fait pas mieux que TWIN

Sur les **365 jours de 2021**, le contraste des émissions avec ou sans état transmis obtient **55,684 %**, contre **55,698 %** pour TWIN (−0,014 point ; IC mensuel descriptif **[−1,762 ; +1,792]** point). Le correcteur change **12 décisions : six corrections et six nouvelles erreurs**. Tous les bras ont les mêmes 188 fenêtres d’ajustement avant 2021 et 65 jours d’activation en 2021. TWIN est conservé ailleurs.

| Bras sur le masque commun | Précision équilibrée | Corrections / dégâts vs TWIN |
|---|---:|---:|
| Trois premières impulsions récentes | 54,026 % | 4 / 10 |
| Contraste d’émissions avec transport | 55,684 % | 6 / 6 |
| Ordre ancien inversé à dates identiques | 56,151 % | 10 / 8 |

Le témoin à ordre ancien inversé est à nouveau devant le vrai ordre, comme [à H+1](../20261213_h1_carry_predictive_contrast/REPORT.md), sans gain établi par rapport à TWIN (IC **[−1,246 ; +2,365]** points). Le contraste véritable est **−0,467 point** sous ce témoin, intervalle recouvrant zéro. Ne promouvoir ni le correcteur ni le témoin. Le plafond rétrospectif **62,785 %** ne disait rien sur le choix des corrections : seules six des 26 erreurs accessibles sont réellement réparées par la tête.

Les 65 activations et le score TWIN ont été reproduits ; trois fixtures UTC et les empreintes exactes passées. Aucun accès à la réserve ni test indépendant. [Protocole](PROTOCOL.md) · [Code](replay.py) · [Mesures](metrics.json).
