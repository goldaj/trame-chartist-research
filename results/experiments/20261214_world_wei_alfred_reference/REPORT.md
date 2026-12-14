# WEI : quatre révisions à référence constante confirmées dans les millésimes ALFRED

Les **huit éditions préspécifiées** sont récupérées dans l’[export officiel ALFRED](https://alfred.stlouisfed.org/series/downloaddata?seid=WEI), avec en-têtes millésimés vérifiés et sans observation future. Dans **4 paires sur 4** le dernier samedi ne bouge pas mais sa valeur est révisée.

| Éditions | Dernier samedi commun | Retard 1 → 2 | Valeurs révisées sur la plage commune |
|---|---|---|---:|
| 21–23 avril 2020 | 18 avril | 3 → 5 jours | 3 |
| 27–29 juillet 2021 | 24 juillet | 3 → 5 jours | 70 |
| 23–24 novembre 2021 | 20 novembre | 3 → 4 jours | 3 |
| 9–12 novembre 2021 | 6 novembre | 3 → 6 jours | 2 |

Un token indexé seulement sur le samedi raterait les quatre révisions. Le cas juillet revisite une grande partie de la fenêtre commune, sans prouver une cause ni une fréquence générale. Utiliser un identifiant par édition et séparer dernier niveau, révision à référence constante et ajout d’un nouveau samedi. Garder une disponibilité au plus tôt le lendemain à minuit New York pour un premier contrôle, car l’arrivée réelle n’est pas observée. La cohorte ne permet pas de mesurer un signal BTC ; aucune réserve ouverte.

Rejeu : formulaire « Observations by Vintage Date, All Observations », CSV, niveau non transformé, plage 2020-03-01 à 2021-11-24 et les huit dates exactes du [protocole](PROTOCOL.md). ZIP original observé : SHA-256 `236afa0e297a5ca12824b2087a10f2104bb8c38df6a4b8b527fd5a0e17cf0d93` (emballage horodaté) ; aucun fichier de valeurs publié. `python check.py EXPORT_ZIP CALENDRIER_TXT`, [calendrier officiel](https://alfred.stlouisfed.org/release/downloaddates?ff=txt&rid=465). Les deux variantes d’URL directe du graphe n’ont pas répondu en 12 s ; le formulaire officiel a fourni un ZIP HTTP 200.