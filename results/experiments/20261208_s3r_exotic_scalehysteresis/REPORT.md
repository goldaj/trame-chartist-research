# H1-679 SCALEHYSTERESIS : garder le désaccord ouvert ne dépasse pas CUT

Deux lectures, sur 3 h et 5 h, peuvent se contredire. Une clause s'ouvre au premier signe opposé et attend un accord non neutre. Les témoins clôturent dès une pause neutre ou décalent la lecture 5 h de deux heures. Les marges des deux échelles réelles sont communes.

| Bras | Direction H+1 équilibrée | Brier |
|---|---:|---:|
| La clause reste ouverte pendant les pauses | 55,687 % | 0,245660 |
| Pause neutre = fin de clause | 55,638 % | 0,245654 |
| Hystérésis, 5 h décalée de deux heures | 55,711 % | 0,245645 |
| Marges seules | 55,677 % | 0,245648 |
| CUT intact | 55,714 % | 0,245642 |

Sur 43 056 fenêtres ajustables, une clause démarre dans 19 111 (44,4 %) et reste ouverte à la fin dans 5 663 (13,2 %). Face à fermeture immédiate, les champs diffèrent dans 12 527 cas et changent 240 décisions. Le +0,049 point contre ce témoin n'exclut pas zéro, IC 95 % [−0,012 ; +0,109]. Face à CUT : −0,027 point [−0,107 ; +0,060]. Rien ne distingue la variante alignée du témoin décalé dans le sens espéré.

[Protocole avant calcul](PROTOCOL.md), [métriques](metrics.json), [outil](../../../research/token_grammar/scalehysteresis_h1.py). Rejeu : `python research/token_grammar/scalehysteresis_h1.py exotic679/a` avec dépendances projet et BLAS mono-thread. Fixtures de pauses et résolution, futur modifié, deux replays privés exacts. IC mensuels par 2 000 tirages et hachages dans les métriques. G1/G2/CX96 non rejoués, CUT apparié. Aucun accès aux réserves ni marchés.
