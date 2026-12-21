# Extrêmes des minutes actives : aucune dégradation sur 120 autres heures
 
[Protocole avant test](PROTOCOL.md) · [Code](check.py) · [Agrégats et empreintes](aggregate.json).
 
Sur le lot disjoint **1–5 octobre 2018**, 102 heures sur 120 contiennent au moins une minute sans volume, aucune heure n'est sans minute active. Haut et bas natifs coïncident à **120/120** tous volumes comme à volume strictement positif, **zéro dégradation**. Aucun extrême ne dépend exclusivement d’une minute sans volume. Les extrêmes des seules clôtures minute ne coïncident que pour **49/120 hauts et 25/120 bas**.
 
Ce contrôle, sur un lot dont les extrêmes complets étaient déjà connus, montre l’absence de régression observée ; il ne réplique pas une nouvelle anomalie comme celle du 22 octobre. Ne pas supprimer les minutes de la grille ni réécrire les témoins préenregistrés. Deux exécutions identiques de `python check.py DOSSIER_RACINE` sur les onze fichiers d’entrée gelés (empreintes dans les agrégats), aucun appel, aucune réserve ni prévision.
