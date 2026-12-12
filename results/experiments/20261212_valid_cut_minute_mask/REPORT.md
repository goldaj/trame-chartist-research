# CUT : le masque neutralise les minutes manquantes dans la chaîne d'entrée testée

[Protocole avant analyse](PROTOCOL.md) · [Code](check.py). Rejeu des vraies fonctions CUT, CUSHION et PIVOT sur quatre heures **synthétiques**, aucune série marché ni prévision lue.

- **60/60** trous unitaires : supprimer n'importe laquelle des minutes de l'heure test masque entièrement ses entrées CUT, son motif répété, les témoins durée fixe/échantillonnée et PIVOT ; les autres heures sont identiques.
- Un écart synthétique de **2 pb** entre le close H1 et la dernière clôture minute, sans trou, déclenche également le masque. Les quatre mutations des prix strictement futurs n'affectent pas l'heure déjà close.
- Modifier l'ensemble des durées observées hors TRAIN ne change ni la durée médiane ni les longueurs échantillonnées par le témoin. En inspection, CUT prend ses tailles de queue dans TRAIN, mais garde pour chaque origine des champs d'âge et taille de choc admissibles déjà observés : le témoin est indépendant pour **la longueur** de sa queue, pas pour tout son vecteur.

Le pointeur `searchsorted` seul peut trouver un index futur quand il y a un trou ; l'égalité exacte des estampilles de CUSHION/PIVOT neutralise cet index pour les sorties testées. Ne pas réutiliser `cut.align` sans ce masque. Ce résultat exclut le défaut testé sur la chaîne telle qu'elle est composée ; il ne valide pas toute la chaîne des données ni l'indépendance du score historique. Aucune modification du repère.

Rejouer `PYTHONPATH=. OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python /chemin/vers/check.py` depuis la racine du code. SHA‑256 des trois fichiers testé CUT `6f573ab6a0c651a520dfd816aad8725ce1dc5a3b796d1157d11e80b3164ea2f1`, CUSHION `83eca2a85a03e7619a5424c7cfc2fa2e6de591abe6ac971052179d4e585c1b52`, PIVOT `1b9cd9324d51628c6b127cfd3a86eb7a5fc509cc491fbea0a34c2f6b3003b6f8`. Ni données ni réserves.