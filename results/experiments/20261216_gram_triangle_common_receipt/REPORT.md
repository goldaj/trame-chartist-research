# GRAM — Un prix triangulaire peut sembler incohérent à cause de son horloge
Deux séries synthétiques et leur ratio exact, avec trois délais de diffusion de zéro à deux ticks. Sur **138 240 origines** et **118 784** où les trois branches ont déjà transmis quelque chose, joindre le dernier prix reçu de chacune invente **79 872 écarts (67,24 %)**. Le résidu vaut zéro par coïncidence sur **24 576** autres origines pourtant non synchrones : résidu nul ne prouve pas une observation commune.

Revenir à la dernière **date de mesure commune déjà reçue** supprime les écarts dans la simulation, pour la même couverture, mais augmente l’âge moyen de **0,97 à 1,61 tick**. Un témoin qui emploie la cote vraie du tick courant donne un zéro parfait en consultant par avance au moins une branche dans **133 120 cas sur 138 240**. Le contrôle aux délais égaux et 237 568 tests de préfixe passent.

Pour le token monde, garder à part la valeur, l'âge et le drapeau de synchronisation. Ne pas prendre le dernier A/B avec le dernier A/USD et le dernier B/USD pour une relation simultanée. Simulation d'une identité connue, pas un score de prévision, ni une piste de transaction.

[Protocole](PROTOCOL.md) · [Code](check.js) (`node check.js`) · [Résultats](results.json).
