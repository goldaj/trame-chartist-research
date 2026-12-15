# GRAM · Certifier le motif terminal avant la clôture, sans regarder le futur

[Protocole](PROTOCOL.md) · [Code](check.cjs) · [Agrégats](metrics.json). Sur **6 561** mots U/D/plat de longueur huit, deux motifs à mêmes comptes et mêmes extrémités se départagent par distance d’édition.

- **Certificat exact : 4 410/6 561** conclusions verrouillées avant le 8e pas, dont **3 300** choix de motif et **1 110** égalités. Les frontières exactes précoces sont aux pas 5, 6, 7 pour respectivement 81, 1 476, 2 853 mots. « Verrouillée » signifie qu’aucun suffixe compatible ne change l’issue, pas qu’un suffixe a été observé.
- **Deux préfixes d’accord ne suffisent pas.** La règle provisoire émet 2 853 fois avant la fin. Dans 395 cas, le motif final est l’autre ; dans 1 066 il y a égalité. Exemple : `UUUDUDDU` penche deux fois pour B et finit à égalité. Le témoin à marge générale est valide mais n’émet jamais tôt sur ces mêmes motifs.
- **L’inventaire n’est pas le mot.** Sur 45 histogrammes U/D/plat, 42 contiennent des mots qui préfèrent A et d’autres qui préfèrent B. Même avec des comptes égaux des deux motifs, B gagne 2 803 fois contre 1 580 pour A : prévoir un témoin de fréquence de motifs si le mécanisme est transféré. Le miroir horizontal testé porte sur la distance complète, pas la frontière causale.

Le trie porte sur les suffixes **possibles**, pas sur de futures bougies. Rejeu `node check.cjs`. Aucun prix, aucun modèle, aucune prédiction directionnelle.
