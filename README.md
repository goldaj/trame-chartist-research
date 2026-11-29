# TRAME — recherche sur un langage chartiste génératif

TRAME étudie si une représentation causale des courbes de marché (rendements, tokens, patches, structures de bougies) permet à des modèles temporels/génératifs de prévoir le sens et l'amplitude des variations de prix. Projet scientifique indépendant de tout bot de trading.

**Statut au 29 novembre 2026 : recherche en pause après S3.1G.** Des modèles ont été entraînés sur BTC/USD spot Bitstamp en D1/H1/M1. Aucun avantage prédictif robuste, aucun produit Predictive v1, aucun profit ni déploiement démontré. Les résultats négatifs sont conservés. Maintenance technique autorisée ; aucune nouvelle campagne ni ouverture des jeux réservés.

**Prochain chantier scientifique à la reprise : S3-R — repartir de la représentation des courbes et explorer plusieurs familles de langages chartistes réellement distinctes.** Rejouer le cycle complet de qualification et de comparaison, avec le socle expérimental acquis ; aucune grammaire gagnante présupposée. Voir [plan de reprise S3-R](research/token_grammar/NEXT_RESEARCH_CYCLE.md).

## Lire dans cet ordre
- [État scientifique et décisions](docs/STATUS.md) — seule synthèse de référence.
- [Backlog de reprise](docs/BACKLOG.md) — travaux techniques et scientifiques différés.
- [Résultats et archivage des preuves](results/README.md) — index des rapports, protocole de conservation.
- [Tests et environnement](docs/TESTING.md) — régression locale/CI.
- [Consignes agents](AGENTS.md) et [journal](docs/CHATGPT_PROJECT_HISTORY.md).
- [Dossier scientifique historique (16/10, édition 2.4)](dossier/recherche_lcm/LIRE_EN_PREMIER.md) : théorie et protocoles figés, pas état actuel ; [bibliographie](dossier/recherche_lcm/BIBLIOGRAPHIE_LIENS.md).

## Organisation
`research/` contient le code, les protocoles et rapports originaux par expérience. `results/` est l'index central et la destination des nouvelles analyses et preuves publiables ; les rapports originaux restent à leurs chemins pour préserver les liens et les hashes. `docs/archive/` contient les anciennes consignes et les définitions de workflows historiques ; `dossier/` et `output/pdf/` conservent l'édition scientifique historique. `main` est la seule branche de référence.

## Données
Deux voies distinctes : [release privée BTC historique](research/btc_h1_m1/README.md) et [import public Bitstamp épinglé](research/data/PUBLIC_DATA_README_20261026.md). Le CSV D1 2012–2026H1 public est déjà versionné ; H1/M1 sont en cache local. Ne pas publier de données privées ou de secrets. L'accès aux données n'autorise ni leur redistribution ni l'utilisation des partitions réservées.

Les études récentes S3.1C–G utilisent TRAIN avant 2020 et MONITOR 2020–2021. L'ancien DEV 2022–2025 a été surexploré ; le holdout 2026 reste gelé. Aucun résultat de performance ne doit être extrapolé au trading réel.
