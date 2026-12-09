# H1-802 HNFRONT · L'heure de création se recoupe, la couverture reste inconnue

Dans deux fenêtres d'avril 2018 et 2021, l'horloge de création de **8/8 publications** échantillonnées concorde entre [l'index Algolia](https://hn.algolia.com/api) et [l'API officielle Hacker News](https://github.com/HackerNews/API). Cela ne prouve ni la présence du mot dans le titre d'origine ni le premier accès public. Le volume indexé ne permet pas de transformer les heures sans correspondance en zéros historiques.

| Fenêtre UTC | Résultats index retournés / annoncés | Titres avec mot exact | Heures distinctes | Hôtes distincts / effectifs |
|---|---:|---:|---:|---:|
| 2–9 avril 2018 | 50 / 52 | 29 | 24 | 18 / 13,25 |
| 5–12 avril 2021 | 29 / 29 | 25 | 24 | 17 / 12,76 |

Le nombre effectif vaut l'inverse de la somme des parts d'hôtes au carré ; il baisse quand des publications se concentrent sur les mêmes sources. Le premier hôte représente **14,81 %** puis **16,00 %** des liens. Sur 27 puis 25 publications avec URL externe, il n'y a que 24 URL distinctes dans chaque fenêtre : reprises exactes sans compter les liens synonymes ou éditions. Deux publications sans URL en 2018 sont gardées dans le volume mais pas dans la diversité. Un volume identique d'heures actives (24) laisse donc des récits tantôt dispersés, tantôt concentrés ; aucune extrapolation de ces deux semaines.

**Provenance :** requête `https://hn.algolia.com/api/v1/search_by_date`, story, bitcoin, `hitsPerPage=50`, `numericFilters=created_at_i>=début,created_at_i<fin` ; première page uniquement et sélection token `bitcoin` dans le titre courant. Les deux réponses indiquent une exhaustivité non confirmée dans leurs métadonnées ; en 2018 une seconde page est annoncée. Comparaison des quatre dates les plus anciennes **parmi les titres retournés** de chaque fenêtre avec le champ `time` des objets story. Pas de points, de commentaires futurs, de prix ni de fit ; aucune identité, titre ni URL source republiée. 60 422 octets, empreintes et agrégats seulement. Deux sorties identiques via `python research/token_grammar/hnfront_h1_802.py exotic802/source exotic802/a.json`. Réserve 2022–26 fermée.

[Protocole](PROTOCOL.md) · [Métriques et provenance](metrics.json) · [Code](../../../research/token_grammar/hnfront_h1_802.py).
