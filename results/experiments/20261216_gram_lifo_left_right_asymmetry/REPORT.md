# GRAM — La pile sait résumer le passé, mais pas un segment traité isolément

**Zéro perte sur 45 927 coupures** si l’on remplace le préfixe par sa pile, puis lit le suffixe brut. **5 856 pertes d’identité** sur les mêmes coupures si l’on remplace le suffixe par sa pile isolée, même avec le préfixe brut. Le solde final reste le même.

Si le préfixe contient K signes survivants, le nombre qu’il perd est au plus K et est exactement la plus forte excursion inverse du cumul du suffixe, bornée à K. Chaque nouveau minimum dans le sens du préfixe efface une barre ancienne supplémentaire ; une remontée ultérieure ajoute une nouvelle barre, elle ne restaure pas l’identité de celle effacée. Les n anciennes barres encore présentes sont les n premières du préfixe. Cette règle retrouve exactement **36 008 identités conservées** et **12 878 piles anciennes vidées**, sur l’ensemble des coupures de la fixture.

Exemple : préfixe « + », deux suffixes « −+ » et « +− ». Les deux suffixes ont une pile isolée vide, mais le premier efface le « + » ancien et le remplace par un neuf ; le second laisse le « + » ancien intact.

Conséquence pour une grammaire multi-échelles : on peut compresser le passé par son état courant, mais si on veut greffer un sous-token fermé calculé sans ce passé, il faut lui faire transmettre au moins une information sur son excursion inverse (et les [franchissements](../20261216_gram_lifo_composition_crossings/REPORT.md) si l’on veut les nouvelles identités). Aucun score BTC ; [protocole](PROTOCOL.md), [code](check.py), [résultats](results.json).
