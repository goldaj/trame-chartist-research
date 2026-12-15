# VALID : ETH/BTC ne rend pas les bascules quotidiennes plus fiables

On utilise le signe ETH/BTC pour ranger les anciens désaccords en régimes : seules les huit dernières réponses déjà closes sous le même signe influencent la décision du jour. Le menu de candidats et ses prévisions sont inchangés. Tous les témoins démarrent à froid en 2020 et utilisent exactement les mêmes 361 jours admissibles par année, avec retour TWIN sur cinq puis quatre jours non admis. Comparer les lignes sur la même année, pas au routeur précédent qui disposait déjà de 2019.

| Année | TWIN | Sans régime | ETH/BTC | ETH/BTC six heures plus tôt | BTC/USD mêmes heures |
|---|---:|---:|---:|---:|---:|
| 2020 | 56,65 % | 59,989 % | 58,55 % | 58,16 % | 58,87 % |
| 2021 | 55,70 % | 52,70 % | 54,05 % | 53,79 % | 55,40 % |

En 2021, l’information ETH/BTC atténue l’échec du routeur sans régime, mais ne bat ni TWIN ni le témoin BTC seul. Le ratio proprement aligné fait six réparations et douze dégradations ; IC apparié face à TWIN [−3,54 ; +0,20] points. En 2020 le ratio conduit à moins de bascules que le témoin sans régime (22 contre 35), et son gain apparent est plus faible que le témoin BTC. **Ne pas promouvoir la rotation par signe ETH/BTC.** Le témoin sans régime à 59,989 % n’atteint pas 60 % avant arrondi.

Les 24 fichiers horaires ETH/BTC sont contrôlés par empreintes SHA-256 ; chaque point doit être une clôture horaire valide. Sept anomalies de format horaire sont écartées lors de la lecture, 17 506 clôtures pré-2022 sont admises globalement. Chaque variable de régime utilise les deux extrémités d’une fenêtre terminée au plus tard 12 heures avant l’origine BTC. Réponses anciennes admises seulement à J−2 par rapport à l’étiquette cible, aucune sortie individuelle ni ouverture de réserve.

[Protocole](PROTOCOL.md), [code de replay](check.py), [métriques](metrics.json). Même commande que l’[oracle d’origine](../20261215_valid_d1_interval_volume_union/REPORT.md), avec les mêmes modules épinglés et l’archive locale ETH/BTC déjà vérifiée.
