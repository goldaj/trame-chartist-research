# H1-289 — BOOKFAULT : le rejeu 2021 invalide un carnet croisé

Le [rejeu du 1er juillet 2021](../20261207_s3r_exotic_bookreplay/REPORT.md) s'est interrompu entre les secondes 40 et 50 de la première minute : après application d'un delta, le meilleur prix d'achat reconstruit est **supérieur** au meilleur prix de vente. Ce n'est ni un niveau dupliqué contradictoire, ni un carnet vide ou verrouillé, ni une inversion de l'horloge de réception. La cause en amont reste inconnue : ce diagnostic ne démontre pas que le carnet réel de l'exchange était croisé au même instant.

Pas de réparation par supposition : jusqu'au prochain snapshot qualifié, l'état reste indisponible. Sur cette minute, 77 états valides, une invalidation, 33 deltas non appliqués faute de snapshot ou après perte d'état. Le parseur amont est inchangé ; les témoins synthétiques sont croisement, verrouillage, niveau conflictuel et côté vide. Deux relectures identiques. Aucun nouvel appel, état détaillé publié, fit ou ordre.

Protocole `1851b7f5ac8c44bf68066719f9b783a45e19f472`. Code `research/s3r_exotic/bookfault_h1_289.py` ; `python -m research.s3r_exotic.bookfault_h1_289 --out exotic289`. [Compteurs et empreintes](metrics.json).
