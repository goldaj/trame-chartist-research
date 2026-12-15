# GRAM : confirmations hors ordre après une prévision

[Protocole gelé](PROTOCOL.md) · [rejeu reproductible](replay.py) (`python replay.py`, bibliothèque standard seulement).

Sur 729 profils de latence, 352 (48,29 %) changent l’ordre de confirmation, et le rapprochement FIFO associe à tort 810 des 4 374 confirmations (18,52 %). Sur 46 656 combinaisons cibles/latences, les trois agrégats affichent exactement 50 % par construction, mais FIFO modifie le score de 2 490 trajectoires (5,34 %) : 1 245 à la hausse, 1 245 à la baisse. Supposer des confirmations à latence minimale modifie 32 520 trajectoires (69,70 %). Le test d’invariance a passé : changer une cible n’affecte aucune prévision strictement antérieure à sa disponibilité.

**À conserver pour TRAME :** journaliser `forecast_id`, `origin_at`, `label_available_at` et la probabilité avant apprentissage. Rattacher la note à l’ID d’origine, même si ce token se ferme après le suivant ; ne jamais déduire la disponibilité du seul horodatage de la bougie. Pour un token déterministe à clôture vérifiée, une égalité des temps est admissible uniquement si la clôture est effectivement reçue avant la décision. Ce test n’est ni un score BTC ni une mesure de fréquence réelle, et n’invalide pas les expériences historiques à clôtures fixes. Réserve 2022–2026 fermée.
