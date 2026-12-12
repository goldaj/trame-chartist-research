# Une file déplacée reste invisible, même si son prix revient

[Protocole](PROTOCOL.md) · [Code](check.mjs) · [Agrégats](METRICS.json). Les **36 traces** des meilleures limites admettent plusieurs variations de la quantité à l’ancien prix pendant le déplacement (252 carnets compatibles). Dans **25 cas**, le signe obtenu en comparant la taille avant départ et après retour peut être inversé par ce qui s’est réellement passé pendant l’absence.

Exemple : meilleur achat (prix 10, taille 1), puis (11,1), puis (10,2). Pendant que 11 est meilleur, le prix 10 peut être vide ou avoir doublé sa taille : même flux apparent, signes opposés. La variation entre les deux extrémités est observée, mais **le trajet** et le moment de la recharge ne le sont pas. C’est pourquoi l’état « déplacé » du [pilote précédent](../20261211_h1_quote_refill_second_grid/REPORT.md) ne doit pas être recodé en recharge continue. Un flux de profondeur correctement initialisé peut suivre la taille nette à ce niveau ; il ne suffit pas à identifier l’ordre individuel, ni l’annulation par rapport à une exécution.

Ce contrôle est synthétique et ne valide aucune amélioration de direction. Rejeu `node check.mjs`, aucun cours, ajustement ou réserve.
