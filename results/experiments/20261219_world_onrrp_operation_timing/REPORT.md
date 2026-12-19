# ON RRP : le début, le résultat et le plafond sont trois variables
[Protocole](PROTOCOL.md) · [Avis NY Fed du 30 mars 2020](https://www.newyorkfed.org/markets/opolicy/operating_policy_200330) · [Avis du 22 septembre 2021](https://www.newyorkfed.org/markets/opolicy/operating_policy_210922).

- **31 mars 2020 :** ouverture exceptionnelle à **12 h 30 New York (16 h 30 UTC)** au lieu de **12 h 45 (16 h 45 UTC)**. Fin inchangée à **13 h 15 (17 h 15 UTC)**. La fenêtre dure 45 minutes au lieu de 30. L’ouverture et la clôture des soumissions ne sont pas un horodatage de réception du montant accepté ; aucun montant ne peut être considéré comme observé à l’ouverture.
- **23 septembre 2021 :** plafond journalier **par contrepartie** porté de **80 à 160 milliards de dollars**. Le doublement de la capacité individuelle est un paramètre connu par avis, pas un doublement du volume accepté ni une mesure de surprise.

Pour TRAME : séparer identifiant d'opération, date d'annonce, début/fin, disponibilité du résultat, plafond et flux. Un témoin « calendrier seul » doit garder les horaires exceptionnels ; un témoin « capacité seule » ne doit pas recevoir le volume ensuite attribué. Conversions vérifiées en `America/New_York`. Pas d'heure de reçu historique, de fichier de montants, de score ni de lecture de réserve.
