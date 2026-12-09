# D1-795 · PETROLEUMVINTAGE

**Quatre éditions archivées retrouvées et épinglées.** Dans trois d’entre elles, le signe hebdomadaire des stocks de brut va à l’encontre de la majorité parmi essence, distillats et propane. Par exemple, le [24 novembre](https://www.eia.gov/petroleum/weekly/archive/2021/211124/includes/analysis_print.php), le brut est en hausse d’environ 0,23 % et les trois autres en baisse ; le [8 décembre](https://www.eia.gov/petroleum/weekly/archive/2021/211208/includes/analysis_print.php), le brut est presque stable mais négatif, alors que les trois autres montent. Le seul signe du brut n’est donc pas un proxy fidèle de la composition dans ce petit lot.

| Édition | Données au | Brut | Essence | Distillats | Propane |
|---|---|---:|---:|---:|---:|
| [17 novembre](https://www.eia.gov/petroleum/weekly/archive/2021/211117/includes/analysis_print.php) | 12 novembre | −0,48 % | −0,33 % | −0,64 % | −0,25 % |
| [24 novembre](https://www.eia.gov/petroleum/weekly/archive/2021/211124/includes/analysis_print.php) | 19 novembre | +0,23 % | −0,28 % | −1,62 % | −1,28 % |
| [1er décembre](https://www.eia.gov/petroleum/weekly/archive/2021/211201/includes/analysis_print.php) | 26 novembre | −0,21 % | +1,89 % | +1,81 % | −1,29 % |
| [8 décembre](https://www.eia.gov/petroleum/weekly/archive/2021/211208/includes/analysis_print.php) | 3 décembre | −0,05 % | +1,81 % | +2,18 % | +0,84 % |

Les ratios divisent le changement hebdomadaire publié par le niveau antérieur reconstruit dans la même édition. Les douze comparaisons entre deux éditions successives sont compatibles avec les arrondis. Chaque édition est datée cinq jours après la date de mesure : ceci ne qualifie ni le premier lot machine ni une règle universelle de calendrier. L’[EIA décrit la sortie nominale WPSR](https://www.eia.gov/todayinenergy/detail.php?id=46139) à 10 h 30 New York en semaine standard, mais la page TWIP ne qualifie pas cette heure. Prochain pas : échantillon de plusieurs années et vérification des semaines fériées, avec disponibilité conservatrice après la fin du jour civil à New York. **Pas de test BTC, de score ni de grammaire ajoutée.**

[Protocole](PROTOCOL.md) prépublié (`2657b54a569165c8868960f9641fc633ed18d834`), [outil de lecture](../../../research/token_grammar/petroleumvintage_d1_795.py), [agrégats et empreintes des pages](metrics.json). Deux répliques identiques des agrégats (`9b30a4e5e476faa254f6c8a989dbd18466c50952bb4006b2ae68ba03b2bc88ec`). Commande : `python -m research.token_grammar.petroleumvintage_d1_795 CACHE SORTIE.json fetch`, puis sans `fetch` pour rejouer localement ; quatre requêtes au maximum.
