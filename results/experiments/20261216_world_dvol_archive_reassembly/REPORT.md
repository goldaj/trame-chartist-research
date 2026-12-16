# WORLD · 216 heures d’octobre récupérées ; le panel DVOL doit encore être réuni

La requête du **23 au 31 octobre** livre 216 bougies conformes. La tranche du 16 au 23 n’a pas donné de réponse HTTP. Avec les 361 heures d’octobre de l’export antérieur, il manque exactement **167 heures**, du 16 octobre à 01 h UTC jusqu’au 22 à 23 h UTC inclus. Les deux chevauchements disponibles après restitution des paquets d’avril et juin restent identiques. Cela porte la couverture **documentée depuis le début à 6 432 / 6 599 heures (97,5 %)**, mais pas la collection réunie à ce chiffre.

| Paquets vérifiés dans la reconstitution actuelle | Résultat |
|---|---|
| Avril, juin, première tranche d’octobre | Les cinq corps restaurés ont exactement leurs empreintes antérieures. |
| Mai et novembre | Reçus et complets ; nouvelles empreintes brutes. Sans les anciens corps, on ne peut pas attribuer l’écart aux valeurs plutôt qu’aux métadonnées de réponse. |
| Juillet, août, septembre, décembre et premières heures manquantes d’octobre | Non reçus dans la reconstitution actuelle ; maintenus non imputés. |
| Panel local identifié par empreinte canonique | **3 481 heures** réunies, non redistribuées. |

Le prochain lot reprend ces seules lacunes en requêtes plus étroites. Conserver un nouveau gel si les anciennes empreintes ne peuvent pas être reproduites ; ne pas assimiler l’archive actuelle au flux reçu en 2021. Aucun modèle, aucun score ni donnée de réserve.

[Protocole](PROTOCOL.md) · [Code](check.py) · [Empreintes et comptes](results.json), commande `python check.py dossier_panel rapport_mensuel_results.json rapport_demi_mois_results.json dossier_demi_mois`.
