# VALID · Rétrodater une frontière lexicale dévoile des lettres futures

[GRAM](../20261211_gram_deferred_lexicon_availability/REPORT.md). Lecteur indépendant qui énumère le plus long préfixe et son premier jour de décision. Concordance complète sur deux lexiques et 65 536 mots par lexique. Deux replays identiques.

- Avec le lexique principal, les tokens visibles diffèrent des tokens rétrodattés à **319 887 / 458 752 origines (69,73 %)**. La fin physique et la disponibilité ne doivent pas être interchangeables.
- Avec des triplets admis dont les bigrammes ne sont pas des mots, **53 784 émissions** ont un retard de **deux** lettres. Si 012 est admis sans 01, la lecture de 010 émet les tokens 0 et 1 à la troisième lettre ; le premier token a fini à la première lettre. Le suffixe encore ouvert ne s'émet pas (pas d'écoulement de fin de fichier).
- Le dictionnaire d'essai ne prend aucun bigramme reliant deux segments discontinus. Pour les replays BTC, traiter comme contrôle distinct la valeur de la lettre de rejet elle-même et l'âge du dernier token visible. Aucun score n'est autorisé à l'index rétrodatté.

[Code](../../../research/trame_parallel/valid_deferred_lexicon_availability.py) · [Métriques](metrics.json). Aucun fit marché.
