# Tests techniques — 29/11/2026

La seule CI active est [TRAME offline regression](../.github/workflows/synthetic-tests.yml), lancée sur main, PR vers main et manuellement. Les 47 définitions d'origine sont préservées à l'identique dans [archive/workflows](archive/workflows/) (incluant l'ancien synthetic-tests.yml). Pas de campagne de marché automatique, de téléchargement de prix, de GPU ou de secrets.

## Exécuter localement
Depuis la racine du clone, Python 3.12 et Git disponibles :

~~~bash
python -m pip install -r requirements-test.txt
python -m pip install 'torch==2.10.0' --index-url https://download.pytorch.org/whl/cpu
python tools/run_tests.py
~~~

Le lanceur découvre les tests `research/test_*.py` et les suites `research/*/test_*.py`, isolées par processus ; une erreur ou un timeout fait échouer la CI. Au moment de la consolidation, 60 modules de test sont inventoriés. Les fixtures incluent des entraînements artificiels courts, les garde-fous temporels et les tests de panel. Le seul test explicitement exclu est `test_vendored_2012_daily_identity_and_complete_range` car il parcourt le CSV réel entier dont les lignes de 2026 ; les autres tests du module restent actifs. Le test de convergence D1 utilise désormais un CSV artificiel à cheval sur la frontière 2022. Le lanceur remplace le cache BTC hérité par un répertoire temporaire vide. Ne réactiver ce test d'intégration qu'avec autorisation et en respectant le gel des données.

## Précontrôle local des fenêtres D1 UTC
Avant un nouveau fit utilisant les bougies H1 ou M1 regroupées par jour, exécuter `PYTHONPATH=. python research/trame_parallel/valid_midnight_marker.py`. Ne pas substituer les ouvertures aux clôtures : un jour complet sélectionne (minuit, minuit suivant]. Le test indépendant avec marqueurs détecte le décalage d'une heure, rejette les trous et vérifie que le futur ne change pas le jour terminé. Aucune donnée marché ni tâche CI supplémentaire.

## Traçabilité
S3.1F/G produisent désormais des rapports V2, avec SHA-256 de l'état entraîné à chaque checkpoint (F) ou état final (G), séparé de l'initialisation. Les panels rejettent les empreintes incohérentes et les V1 ; pour lire les anciennes preuves, utiliser le code historique au SHA du run, ne pas leur inventer de champs. La fonction partagée `_source_code_commit` refuse les worktrees sales pour les expériences déclarées réelles ; conserver les sorties hors du clone. Le hash de state_dict couvre paramètres et buffers, non l'optimiseur, et ne remplace pas l'archive du checkpoint.

## Interprétation
Une CI verte vérifie les assertions effectivement exécutées, pas la qualité financière, la provenance complète des données, les performances GPU ni une réplication scientifique. Première validation complète après isolation du cache et ajout du vérificateur : [run 46293363647](https://github.com/goldaj/trame-chartist-research/actions/runs/46293363647), commit `50ad96bcdc0f719027d2c0d044b561e40e8639f6`, 254 tests dans 21 suites, 21/21 réussies. Les suites S3-R ajoutées en décembre utilisent la découverte en paquet et les dépendances épinglées. Vérification du 6 décembre : [run 47659410126](https://github.com/goldaj/trame-chartist-research/actions/runs/47659410126), 274 tests et 24 suites réussies. Un test D1 réel est volontairement exclu. Vérifier le statut du workflow au SHA courant après chaque changement de code. Les anciennes campagnes sont archivées ; leur réactivation exige un nouveau protocole et une autorisation explicite.


### Contrat commun pour agréger des bougies déjà indexées à leur clôture

Utiliser [le helper et sa fixture](../results/experiments/20261211_gram_utc_multiscale_cut_contract/REPORT.md). Vérifier que le **chemin de code réellement appelé** agrège jusqu'à la clôture incluse, rejette les heures manquantes, et ne change pas si les valeurs après la coupure sont modifiées. L'égalité d'agrégation directe et imbriquée doit être contrôlée pour les nouvelles grammaires multisca­laires. Les cinq anciens ports à horloge décalée sont remplacés par D1-1200.

## Précontrôle H1 : origine et clôture cible

Pour toute fenêtre d’information proche de l’heure de prévision, lancer `OPENBLAS_NUM_THREADS=1 python research/trame_parallel/gram_h1_origin_timestamp_guard.py`. Dans les archives de résultats, `t` indexe la clôture **cible** et l’origine de H1 est `t - 3600`. Appliquer le tampon à l’origine et tester `audit(t, fenêtres_closes, tampon)`, avant ajustement. [Contrôle](../results/experiments/20261211_gram_h1_origin_timestamp_guard/REPORT.md).

## Garde commune de l’origine pour les sources externes

Lancer `node research/trame_parallel/valid_common_origin_h1_d1_guard.mjs` pour les cas limites. Ne joindre ni un vintage ni une cote sur la clôture cible : calculer d’abord origine = clôture cible moins horizon. [Résultats et limites](../results/experiments/20261211_valid_common_origin_h1_d1_guard/REPORT.md).

## 26 décembre 2026 — sources gelées

[Échec avant correction](https://github.com/goldaj/trame-chartist-research/actions/runs/51561224895). H1-1072 et D1-1086 ont des premières transcriptions invalides, remplacées avant usage par [db6ae92af](https://github.com/goldaj/trame-chartist-research/commit/db6ae92af) et [c94617f55](https://github.com/goldaj/trame-chartist-research/commit/c94617f55). Une trace de gel cite toujours le premier fichier H1. Garder les originaux aux mêmes chemins.

Exécuter `python -B tools/check_source_syntax.py` puis la CI native. Le contrôle vérifie les deux empreintes Git en calculant le SHA-256 du contenu LF, exige les erreurs de syntaxe aux lignes 87 et 1 respectivement, vérifie la présence des v2 et compile les autres fichiers Python de research et tools, sans les importer. 3 371 sources compilées et deux témoins vérifiés lors de cette passe. Sur copies temporaires, archive altérée, v2 absente, v2 syntaxiquement invalide et faute supplémentaire ont bien échoué. Les anciennes commandes compileall brutes restent rouges sur les deux archives par construction. Aucun changement des tests de réserve.

Les [comparaisons statistiques facultatives](../PROJECT_TOOLKIT.md) s’exécutent à part. Ne pas traiter ces résultats comme preuve empirique ou signal de marché.
