# UKMPD pré-2022 · Une surprise ne devient observable qu’après sa fenêtre de mesure

[Protocole](PROTOCOL.md) · [Code](check.py) · [Agrégats](metrics.json). [Classeur officiel WP 1050](https://www.bankofengland.co.uk/working-paper/2023/measuring-monetary-policy-in-the-uk-ukmpd) (version révisée d’avril 2026), téléchargé et épinglé. Lecture limitée aux deux champs horaires et de statut des lignes pré-2022. **368 événements sur 345 dates** : 247 jours MPC seuls, 75 conférence seule, 23 avec les deux. En 2017–2021, 38 annonces et 20 conférences. Les deux types ne constituent pas deux dates indépendantes quand ils coïncident.

| Date d’exception | Ligne du classeur, UTC | Premier calcul sous la fenêtre standard, pas une heure de réception |
|---|---|---|
| 11 mars 2020 | Aucune ligne | Ne pas remplacer l’événement officiel par zéro |
| 19 mars | MPC 14:33 | 15:03 UTC |
| 26 mars | MPC 12:00 | 12:30 UTC |
| 6 août | Conférence seulement, 07:30 | 08:45 UTC |
| 5 novembre | Conférence seulement, 08:00 | 09:15 UTC |

Les deux annonces d’août et novembre **sont documentées ailleurs** ([horloge BoE](../20261214_world_boe_mpc_clock_exceptions/REPORT.md)) : leur absence ici ne dément pas les annonces avancées, et ne justifie pas de dater la série « surprise d’annonce » sur la conférence. Le manuel [§2.2.1 / figure 1](https://www.bankofengland.co.uk/-/media/boe/files/working-paper/2023/measuring-monetary-policy-in-the-uk-the-uk-mpesd.pdf#page=10) mesure une médiane post-événement ; minimum mécanique +30 min pour l’annonce et +75 min pour la conférence standard. Les heures calculées ci-dessus sont donc des **bornes de reconstruction conditionnelles au protocole standard**, pas des réceptions ni des preuves que les exceptions ont exactement la même fenêtre. Un signal combiné ne précède pas son composant le plus tardif.

Fichier révisé en 2026 : ni les surprises rétrospectives ni les facteurs estimés ne sont certifiés comme valeurs d’époque. Avant fit, vérifier les fenêtres atypiques et soit recomposer une surprise observable à partir de cotations datées, soit garder seulement la date d’annonce comme contrôle. Aucun score ni valeur brute de surprise diffusée, aucun champ de surprise réservé lu. `python check.py OFFICIAL.xlsx`.
