# Grammaire de facteurs conditionnels disjoints J+1

Protocole [gelé](PROTOCOL.md) au commit 833cb2b9db6f02f3848176715a46f0ad5bdbdee4. 42 ajustements exploratoires, fixtures PASS : 256 mots, 40 états, normalisation exacte hors lissage, invariance du préfixe. Aucun accès réserve. Même cible de clôture, témoin local, aucun prix ou décision individuelle publié.

| Fenêtre | TRAIN | TEST | LAST | BAG | JOINT | INDEP | CHAIN | STAR | REVERSE |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 2015–2015 | 1087 | 365 | 44.059 | 55.986 | 52.135 | 50.939 | 50.706 | 49.160 | 53.083 |
| 2016–2016 | 1452 | 366 | 53.068 | 55.110 | 56.282 | 54.212 | 56.053 | 53.260 | 54.496 |
| 2017–2017 | 1818 | 365 | 46.597 | 47.288 | 47.414 | 50.332 | 53.433 | 44.774 | 54.155 |
| 2018–2018 | 2183 | 365 | 55.632 | 47.965 | 48.190 | 48.359 | 50.436 | 49.329 | 49.682 |
| 2019–2019 | 2548 | 365 | 51.005 | 53.794 | 50.939 | 55.327 | 51.702 | 52.551 | 50.356 |
| 2020–2021 | 2913 | 731 | 57.362 | 50.398 | 53.094 | 53.553 | 52.836 | 50.642 | 51.975 |

BA en %. 2017 CHAIN +6.836 pp vs LAST, borne +0.612 pp, mais REVERSE supérieur et lui aussi borne positive. En 2020/21 INDEP 53,553 % contre 57,362 %, CHAIN 52,836 %, JOINT 53,094 %. Aucune preuve de transport. Les 40 cellules de joint sont toutes occupées en TRAIN dès 2016, mais cela ne suffit pas à estimer une orientation stable. Voir [agrégats](metrics.json), avec réparations et dégradations par classe. Aucun 60 % confirmé, aucun réglage après résultat. Lissage individuel fait que les marges ne sont pas strictement cohérentes entre facteurs ; la normalisation testée concerne les marges exactes non lissées, pas une affirmation de calibration du modèle. Exécuter `node run.js <CSV tronqué exact>`. Source et limites dans protocole.
