# H1 · Le lot mensuel réduit les requêtes, pas forcément le volume

[Protocole avant analyse](PROTOCOL.md) · [sondage](head.sh), `bash head.sh` (HEAD uniquement). [Format officiel Binance](https://github.com/binance/binance-public-data#data-information). Aucun ZIP téléchargé.

| Mois | Taille mensuelle aggTrades (HEAD 200) | Heures calendrier au plus | Archive trades brute |
|---|---:|---:|---|
| Janvier 2019 | 93 204 261 octets (88.89 MiB) | 744 h | Délai dépassé |
| Novembre 2021 | 566 323 681 octets (540.09 MiB) | 720 h | Délai dépassé, idem une réplique ciblée |

Sous l'ancien repère de **192 MiB**, janvier seul tient, novembre dépasse **2,81 fois** ce plafond. Les deux tailles agrégées varient d’un facteur **6,08**. Un objet mensuel et son empreinte réduiraient les requêtes par rapport à environ 30 paires quotidiennes, mais les octets et le régime restent déterminants. Aucun résultat de compression brut/agrégé mensuel n’est déduit des HEAD manquants.

La taille ne valide ni couverture continue ni guard d'entrée : 744 h calendaires en janvier ne donnent pas 744 h d’apprentissage, et le rapprochement brut/agrégé n’a été réalisé que sur une journée de ce mois. Prochaine option avec budget stable : inventorier les jours admissibles avant récupération et documenter le biais du filtre, ou tester un traitement avec agrégats locaux streamés sous budget explicite, sans confondre temps d'exécution marché et réception. Aucun label, score, ordre ni réserve.