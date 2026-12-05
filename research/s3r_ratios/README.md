# TRAME · ratios et niveaux relatifs

[Protocole](PROTOCOL.md) · [Rapport](../../results/experiments/20261205_s3r_ratios/REPORT.md) · [Matrice](../../results/experiments/20261205_s3r_ratios/MATRIX.md).

Réécrire les six représentations du comparatif précédent, puis les comparer aux mêmes modèles sur **les mêmes cas** BTC/USD spot Bitstamp : entraînement avant 2020, MONITOR 2020–2021 (déjà exploré), ni 2022–2025 ni 2026 utilisés. C'est un test de la représentation d'entrée, pas une simulation de portefeuille.

Depuis la racine du dépôt et dans l'environnement du [comparatif précédent](../s3r_btc/README.md), reconstituer les trois panels D1/H1/M1 et le dossier privé de référence. Puis :

~~~sh
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
python -m unittest -v research.s3r_ratios.test_contract
python -m research.s3r_ratios.run --smoke --reference /tmp/trame-btc-private/raw_aggregate.json --jobs 3 --out /tmp/ratios-smoke
python -m research.s3r_ratios.run --reference /tmp/trame-btc-private/raw_aggregate.json --jobs 6 --out /tmp/ratios-private
python -m research.s3r_ratios.summarize --previous /tmp/trame-btc-private --current /tmp/ratios-private --out /tmp/ratios-public
python -m research.s3r_ratios.replay_check --previous /tmp/trame-btc-private --current /tmp/ratios-private
~~~

Ajouter au besoin `--panels /chemin/panels` aux trois outils d'entraînement et de vérification. Pas de nouvelle acquisition : le runner vérifie les empreintes des trois panels face au run précédent. Le résumé contrôle aussi les paramètres initiaux par paire. Seuls agrégats, métriques par environnement de test, empreintes et code sont publiés ; pas les cours, prédictions individuelles ni poids.
