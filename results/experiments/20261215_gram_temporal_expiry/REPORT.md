# GRAM · Expirer un signe change les dates, même à compte égal

Limiter les signes ouverts à trois pas d'âge réduit leur mémoire maximale de huit à quatre positions dans cet essai de 6 561 mots. FIFO expirant produit 10 938 annulations et 5 052 expirations, contre 10 474 et 6 240 pour LIFO. En l’absence d'expiration, FIFO produisait 11 496 annulations. On ne doit pas compter les expirations comme annulations.

FIFO et LIFO expirants ont un nombre égal d’annulations sur 6 097 mots, mais des dates différentes dans 166 de ces mots (2,72 %). Sur le témoin FIFO avec/sans limite : dates différentes dans 140 des 6 027 mots à nombre égal. Exemple [-1,-1,-1,-1,0,+1,+1,-1] : dates [6,7] ou [6,8] malgré deux annulations dans les deux cas. À l’opposé des FIFO/LIFO sans expiration, le maintien des dates ne découle plus de la règle : seule une analyse appariée peut isoler le contenu. Aucun score de marché.

[Protocole](PROTOCOL.md) fixé à `de265529c8989da48e8aef952bffb34027971fbb`, [mesures](metrics.json), [code](check.py), rejeu `python check.py`. Chaque préfixe et la conservation des signes ont été vérifiés. Aucune réserve ouverte.