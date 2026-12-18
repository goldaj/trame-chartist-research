# TRAME : cinq changements oracle peuvent franchir 60 % même avec des réponses décalées

**Diagnostic, pas une prévision.** Sur 731 jours BTC de 2020/21, le même oracle choisit jusqu'à cinq changements parmi les mêmes sept experts. Les prédictions restent en place. On décale les étiquettes par multiples de sept jours, ensemble pour tous les experts mais indépendamment dans chaque année (2 601 couples).

- **Vraies réponses :** oracle 60,36 %, TWIN 56,32 %, écart +4,04 points.
- **Réponses décalées :** médiane 55,51 %, 95e centile 58,47 %, maximum 61,51 %. **18 rotations sur 2 601** franchissent 60 % ; neuf égalent ou dépassent le score absolu réel.
- **Écart sur le TWIN décalé :** médiane +5,47 points, 95e centile +7,68. 2 452 rotations égalent ou dépassent l'écart réel. La rotation dégrade aussi le repère : l'écart apparié et le niveau absolu ne répondent pas à la même question. La capacité à choisir quelques changements après coup peut gonfler l'écart, sans faire d'un oracle un estimateur prédictif.

Le [témoin précédent](../20261218_frozen_multiple_grammar_placebo/REPORT.md), limité au meilleur expert fixe, ne franchissait jamais 60 % : autoriser cinq commutations change la capacité de sélection. Ces rotations dépendantes et leurs raccords ne donnent pas une p-valeur et ne sondent pas tout l'espace des modèles. Elles ne démontrent ni absence de signal ni validation du score de 60,36 %. Le [routeur causal au même budget](../20261218_d1_budgeted_causal_router/REPORT.md) n'a retenu aucun réglage en sélection. Réserve 2022–2026 fermée, aucun signal individuel publié.

[Protocole avant calcul](PROTOCOL.md) · [Code](run.py) · [Métriques](metrics.json).
