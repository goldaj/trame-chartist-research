# WORLD · Le répertoire CME est visible, pas ses trois classeurs de contrôle

L’[archive CME des volumes quotidiens](https://www.cmegroup.com/ftp/daily_volume/) liste les trois entrées ; l’[avis de cotation](https://www.cmegroup.com/notices/clearing/2019/12/Chadv19-398.html) situe le lancement des options sur futures BTC au 13 janvier 2020, séance ouverte la veille.

| Date de séance dans le nom | Horodatage affiché par le répertoire (zone inconnue) | Téléchargement intégral tenté |
|---|---|---|
| 13 janvier 2020 | 14 janvier 03:41 | Délai réseau expiré ; nouvel essai HTTP 503 |
| 17 janvier 2020 | 20 janvier 00:01 | HTTP 503 |
| 31 décembre 2021 | 4 janvier 2022 09:30 | HTTP 503 |

Les réponses 503 sont du texte de 85 octets, pas des fichiers Excel. Aucun contenu, champ options BTC, côté put/call, chiffre de volume, unité ou champ d’intérêt ouvert n’a été vérifié dans ces fichiers. Aucun zéro n’est déduit. La date de modification d’un fichier n’est pas sa première diffusion, ni celle de ses données ; l’écart vendredi–lundi ou vendredi–mardi n’établit pas l’heure observable par un modèle. [La documentation CME](https://www.cmegroup.com/market-data/volume-open-interest.html) distingue par ailleurs le rapport préliminaire de fin de journée du bulletin officiel du lendemain matin. L’existence d’un fichier historique n’autorise donc pas la jointure au prochain minuit.

Prochaine étape utile, sans répéter la même requête : chercher un bulletin historique distinct ou un extrait public officiel daté et contrôler les conditions d’usage avant une collecte. Tester la contribution hors menu de J+1 uniquement après confirmation des champs et de leur horloge. Aucun achat, aucun fit, aucun score et aucune donnée de la réserve testée.
