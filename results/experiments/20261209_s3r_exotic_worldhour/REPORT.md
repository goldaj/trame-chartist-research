# H1-928 · WORLDHOUR
Prévoir le prochain token monde **à l’heure**, dans le même schéma à cinq blocs que le [pilote quotidien](../20261209_s3r_d1_worldtoken/REPORT.md). Les trois champs discrets ne sont jugés que pour un bloc nouveau, l’état est toujours jugé, et aucune information sur l’événement réalisé n’entre dans les prévisions. [Protocole](PROTOCOL.md) · [Code](../../../research/token_grammar/worldhour_h1_928.py) · [Agrégats](metrics.json).

Sur **6 599 transitions** :
- **143 tokens complets exacts, 2,17 %**, contre **42 (0,64 %)** pour le calendrier/fréquences et **41 (0,62 %)** pour calendrier/persistance.
- La perte moyenne par bloc passe de **2,034 à 1,776 bit**, écart −0,259 (IC descriptif par mois de −0,283 à −0,233). À ne pas lire comme une confirmation indépendante : les fenêtres horaires se chevauchent.
- **Zéro token complet exact sur les 17 heures d’annonce macro** et zéro détection d’annonce M2/CPI en choix le plus probable, malgré plus de 99,8 % de précision d’état pour ces blocs. Avec datation séparée, le contenu discrétisé est donné exactement pour 5/9 mises à jour M2 et 1/8 CPI (scores sur les événements réels uniquement). Ce n’est ni la valeur numérique de la publication ni son anticipation horaire.
- Les trois blocs de marché ne sont pas également bien prévus : nouvel état et trois champs corrects 28,23 % BTC, 28,46 % ETH, 23,66 % PAXG. ETH/PAXG ont des origines incomplètes ; le modèle peut y prévoir l’absence plutôt qu’une cotation fictive.

10 912 transitions TRAIN. Le H+1 n’a pas encore reçu le calendrier BLS qualifié injecté dans D1-840 ; il est ici comparé au calendrier générique. Macro horaire et quotidienne partagent des publications, pas deux validations indépendantes. La direction du BTC n’a pas été lue ni prédite, réserve fermée, deux replays privés et agrégés identiques, aucun ajout au registre des grammaires.
