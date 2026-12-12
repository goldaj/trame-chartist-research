# VALID — Recomposer une plage seulement quand tous ses octets sont là

La tranche logique [64,128[ est reconstituée à l’identique sur **65 essais** (64 ordres d’arrivée de huit sous-plages, et quatre sous-plages plus larges), SHA-256 `9afaeef005e286957ee9a18a2481a75c7fc7ba74bae8de50ffa6127b12a62cae`. **Sept cas rejetés** : statut 200, total incohérent, troncature, trou, recouvrement, altération sans nouveau hash, et altération avec hash de segment recalculé mais digest attendu de tranche différent.

Sur la vraie archive, les segments vérifiés peuvent être gardés séparément. N’ajouter une plage logique au cache principal qu’après continuité et tailles exactes. Sans empreinte antérieure de cette plage logique, un hash neuf détecte les mutations locales futures mais n’authentifie pas l’objet d’origine. Vérifier la somme éditeur lorsque le fichier entier est disponible. La fixture débloque la méthode de reprise, pas l’horodatage ni les prix.

`python check.py`, [protocole](PROTOCOL.md). Aucun accès réseau, donnée de marché ou score.
