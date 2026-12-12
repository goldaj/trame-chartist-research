# Tickets typés : aucun choix irréversible ne peut toujours être optimal

[Protocole avant analyse](PROTOCOL.md) · [Code](check.js) (`node check.js`) · [Neuf suffixes](metrics.json). Flexible F accepte rouge/bleu jusqu’à t=2, spécialisé R accepte rouge jusqu’à t=3. La confirmation rouge à t=1 est commune aux deux futurs. Les scores du tableau sont des bornes **en accordant même un oracle à toutes les décisions suivantes**.

| Futur après le préfixe | Maximum hors ligne | Donner t=1 à F | Donner t=1 à R | Ne pas consommer à t=1 |
|---|---:|---:|---:|---:|
| Bleu à t=2 | 2 | 1 | 2 | 1 |
| Rouge à t=3 | 2 | 2 | 1 | 1 |

La décision d’expiration (« F d’abord ») échoue dans le premier futur ; la spécificité (« R d’abord ») échoue dans l’autre. Tout choix irréversible a un regret maximal d’au moins un appariement, même si une règle randomisée peut répartir ce regret : avec les deux branches équiprobables, elle obtient au plus 1,5 fermeture en moyenne au lieu de 2. C'est un résultat sur ce duel, pas une fréquence empirique.

**Grammaire à tester, pas correction rétroactive.** À t=1 on peut conserver « une confirmation acquise, identité F ou R » et l’ensemble des états de tickets restants. Les deux futurs permettent ensuite d’écarter un état, mais pas de publier avant l’événement une identité qui n’était pas connue. Si le modèle utilise le type à t=1, il doit recevoir un ensemble, un indicateur d’ambiguïté ou des probabilités TRAIN, pas le type résolu après coup. Une validation utile mesurerait les ambiguïtés avant seuil, la dérive de budget de l’ensemble d’états, puis comparerait branche fixée, agrégation sans identité, et branchement borné, sur même support. Aucun score BTC ni ouverture de réserve.
