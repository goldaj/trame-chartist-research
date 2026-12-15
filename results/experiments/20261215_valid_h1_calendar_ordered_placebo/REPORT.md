# VALID · Préserver les séries d’erreurs ne sauve pas le 60 % rétrospectif

Après avoir vu les réponses 2020, choisir quelles heures de la semaine corrigent CUT donne 60,59 %. **Avec un placebo qui conserve l'ordre cyclique des erreurs par mois et côté CUT, 123 des 128 répétitions atteignent elles aussi 60 % ou plus.** Médiane 60,38 %, intervalle descriptif de 60,04 à 60,65 % (5e–95e centiles). La conclusion du mélange simple tient encore avec ce témoin moins destructeur.

| Heure de la semaine × côté CUT, choix après réponses | 2020 | 2021 |
|---|---:|---:|
| Données historiques | 60,59 % | 57,91 % |
| Mélange simple, médiane | 60,31 % | 57,90 % |
| Rotation des réponses, médiane | 60,38 % | 57,88 % |
| Rotations atteignant 60 % | 123/128 | 0/128 |

Le modèle [gelé sur TRAIN](../20261215_valid_h1_calendar_cell_hindsight/REPORT.md) ne dépasse CUT en aucune des deux années. Nous n’avons entraîné aucun nouveau modèle ici. La rotation préserve simultanément le nombre de hausses, les erreurs CUT, leur ordre cyclique dans chaque groupe et le nombre total de réparations accessibles. Elle ne préserve ni les intervalles réels entre erreurs ni toutes les dépendances entre groupes; ces répétitions ne constituent pas une estimation générale du taux de faux positifs de TRAME. Elles montrent qu'un seuil franchi en choisissant les créneaux a posteriori est insuffisant, même sur ce placebo plus fidèle.

[Protocole](PROTOCOL.md) avant calcul `84ae6cfba894d3327e75f967c1c4c591bea5c6c9`. Rejeu `python check.py <prédictions-CENSOR-épinglées.npz>`; [scores](metrics.json), [code](check.py). Aucun masquage de dates de test, réserve fermée.