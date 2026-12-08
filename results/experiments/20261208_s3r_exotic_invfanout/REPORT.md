# H1-568 INVFANOUT — qualification, sans prévision

[Protocole préalable](PROTOCOL.md), [mesures](metrics.json), [outil](../../../research/token_grammar/invfanout_h1.mjs). KIT mesure les annonces reçues par ses moniteurs allemands ; ni délai global de réception par chaque pair, ni nombre de transactions uniques. Les rangs p50/p90/p99 sont en millisecondes, séparés pour les annonces de transactions et de blocs. L’[équipe KIT](https://www.dsn.kastel.kit.edu/bitcoin/) indique CC BY 4.0 et le [rapport publié le 8 mars 2019](https://publikationen.bibliothek.kit.edu/en/1000091933) documente la publication de données. Il ne prouve pas à quelle heure chaque agrégat étudié était public, ni que sa version était celle de l'archive actuelle.

## Lecture de l'archive

La requête raw plafonnée a expiré (zéro octet). Lecture réussie par plages via l'API du [miroir racine](https://github.com/bitcoin-data/bitcoin-stats-archive/blob/dsn-bitcoin-monitoring/invstat.gpd) : 1–36 043, seul blob `4f88ed126b5b36c525656765306dad77a29d5db3`, dernier relevé fini à 23:55:19.994 UTC le 31/12/2021. Ne traiter que les fenêtres 2017–21 ; vérification séparée des [20 premières fenêtres d'I](https://github.com/bitcoin-data/bitcoin-stats-archive/blob/dsn-bitcoin-monitoring/I/invstat.gpd).

- **35 546 lignes, 34 643 fenêtres distinctes**. 903 répétitions avec exactement les mêmes champs numériques, toutes en 2021 ; 33 reculs d'heure de début dans l’ordre du fichier. Ne pas traiter chaque ligne comme une observation ni déduire une coupure d'un écart dans l'ordre du fichier.
- En triant et unionnant les intervalles (pas des origines éligibles), couverture **4,10 % en 2017**, **94,06 % en 2018**, **99,53 % en 2019**, **99,85 % en 2020**, **97,48 % en 2021**. Le plus grand trou 2021 est de **175,29 h** après union. En 2019, même 20 fins projetées partagent une heure d’admission, avant toute règle de reconduction.
- **35 546 fins hors heure ronde** et aucune durée exactement égale à 3 600 s. Avec un garde de 1h, arrondir d’abord vers le bas avance chaque date d’admission d'une heure. Exemple : 19:57:08.037 UTC le 31/03/2020 → **21:00 UTC**, et non 20:00. Le garde est une hypothèse, jamais une preuve de parution.
- 129 lignes racine avec au moins un percentile bloc à zéro ; aucun percentile désordonné. Dans les 20 premières fenêtres d'I à partir de **09:05:49 UTC** le 15/12/2021 (epoch en UTC, libellé de la source à 10:05), 14 ont les trois percentiles bloc à zéro. Ne pas assimiler zéro à propagation instantanée ni fusionner racine et I.

## Suite

Source candidate, rien d'ajusté. L'admission demande un historique de publication des agrégats, une règle sur doublons et collisions, et un décompte d'origines réellement ajustables. Pour reproduire : conserver les lignes racine 1–36 043, la sous-plage 20 000–20 024, et les 20 premières d'I, puis `node research/token_grammar/invfanout_h1.mjs root.gpd sample.gpd I.gpd`. Deux calculs en mémoire concordants sur les mêmes plages ; fichiers bruts non publiés ici. Réserve fermée, aucun ordre.
