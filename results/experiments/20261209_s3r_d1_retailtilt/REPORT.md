# D1-817 · RETAILTILT

**Les trois communiqués annoncent +0,6 % de ventes, mais masquent des compositions très différentes.** Les taux sont mensuels, ajustés des effets saisonniers et du calendrier, pas de l’évolution des prix. Le calcul se base sur la première colonne « Advance » du tableau 2, pas sur les variations en glissement annuel.

| Mois de l’estimation | Heure annoncée UTC | Total | Stations-service | Détaillants hors magasin | Écart hors magasin − stations |
|---|---|---:|---:|---:|---:|
| [Juin 2016](https://www2.census.gov/retail/releases/historical/marts/adv1606.pdf) | 15 juillet, 12 h 30 | +0,6 % | +1,2 % | +1,1 % | −0,1 point |
| [Septembre 2016](https://www2.census.gov/retail/releases/historical/marts/adv1609.pdf) | 14 octobre, 12 h 30 | +0,6 % | +2,4 % | +0,3 % | −2,1 points |
| [Décembre 2016](https://www2.census.gov/retail/releases/historical/marts/adv1612.pdf) | 13 janvier 2017, 13 h 30 | +0,6 % | +2,0 % | +1,3 % | −0,7 point |

L’écart change de **2 points** entre juin et septembre malgré le même chiffre total. Cela ne veut pas dire que les ventes hors magasin ont diminué : la progression est moins rapide que celle des stations. Les erreurs types du tableau 3 sont des valeurs médianes de séries, non des intervalles propres au spread de ces dates ; les valeurs ambiguës à extraire pour septembre restent absentes et aucune covariance n’est supposée. La date de mesure n’est pas celle où l’information devient connue : décembre entre seulement en janvier, et 08 h 30 Eastern passe de 12 h 30 à 13 h 30 UTC. Première réception machine non démontrée. Sources originales dans [l’archive Census](https://www.census.gov/retail/marts/historic_releases.html).

À étendre par éditions avant de tester un prédicteur : valider le nombre d’événements réellement distincts et les retards, comparer total seul à l’écart par canal, puis contrôler auto/essence et ne pas traiter le spread comme une surprise de consensus. Deux éditions ici sont nominalement disponibles avant 2017, pas de modèle ajusté ni d’ouverture des cibles BTC.

[Protocole préalable](PROTOCOL.md) · [Code](../../../research/token_grammar/retailtilt_d1_817.py) · [Métriques et empreintes](metrics.json). Deux répliques hors réseau concordantes avec `pdftotext -layout`. Aucun PDF brut redistribué. Depuis la racine, sur les trois PDFs épinglés dans le dossier source :
```sh
python research/token_grammar/retailtilt_d1_817.py /chemin/vers/les-trois-pdfs /tmp/trame-retailtilt.json
```
