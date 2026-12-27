# TRAME — recherche sur un langage chartiste génératif

TRAME étudie si une représentation causale des courbes de marché (rendements, tokens, patches, structures de bougies) permet à des modèles temporels/génératifs de prévoir le sens et l'amplitude des variations de prix. Projet scientifique indépendant de tout bot de trading.

**Le 10 décembre 2026, les recherches exploratoires H+1 et J+1 ont repris, après la pause de novembre.** La réserve 2022–2026 reste fermée. Aucun avantage prédictif robuste, aucun produit Predictive v1, aucun profit ni déploiement démontré. Les résultats négatifs sont conservés ; voir [l’état scientifique](docs/STATUS.md) pour les résultats et le périmètre.

**Chantier scientifique : S3-R — repartir de la représentation des courbes et explorer plusieurs familles de langages chartistes réellement distinctes.** Rejouer le cycle complet de qualification et de comparaison, avec le socle expérimental acquis ; aucune grammaire gagnante présupposée. Voir [plan de reprise S3-R](research/token_grammar/NEXT_RESEARCH_CYCLE.md).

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

## Licence

La [licence MIT](LICENSE) couvre le code, les analyses et la documentation créés par goldaj. Les données de marché et les éléments dérivés soumis à des conditions tierces conservent les termes de leurs sources ; la MIT ne les relicencie pas. Voir [le contrôle Binance Vision du 27 décembre](research/data/20261227_binance_vision_terms_gate/REPORT.md) pour les limites de réutilisation des lots dépendant de cette source. La [notice des données Bitstamp](research/data/PUBLIC_DATA_README_20261026.md) précise les segments concernés par CC BY-SA 4.0 et CC BY 4.0 et les attributions à conserver.
