# TRAME S3-R : qualification synthétique des représentations

- [Hypothèses et note de discussion](HYPOTHESES.md), y compris le token riche **CX1**.
- [Protocole avant le run complet](PROTOCOL.md).
- [Rapport, matrice et preuves durables](../../results/experiments/20261205_s3r_synthetic/REPORT.md).

Aucune donnée de marché n'est lue ou téléchargée. Aucun ordre, GPU, entraînement Codex délégué, workflow ajouté, ni jeu réservé ouvert. Cette qualification ne relance pas une campagne réelle.

## Rejouer depuis la racine

Dans un environnement virtuel Python 3.12, installer les dépendances épinglées :

```sh
python -m pip install -r research/s3r_synthetic/requirements.txt
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
python -m unittest -v research.s3r_synthetic.test_synthetic
python -m research.s3r_synthetic.sondes_mecanismes
python -m research.s3r_synthetic.sonde_complementarite
python -m research.s3r_synthetic.sonde_copies
python -m research.s3r_synthetic.run --smoke --out /tmp/trame-s3r-smoke.json
python -m research.s3r_synthetic.run --jobs 4 --out /tmp/trame-s3r-replay.json
python -m research.s3r_synthetic.evidence \
  results/experiments/20261205_s3r_synthetic/metrics.json.gz \
  --replay /tmp/trame-s3r-replay.json --markdown /tmp/trame-s3r-matrix.md
python -m research.s3r_synthetic.contrasts results/experiments/20261205_s3r_synthetic/metrics.json.gz
python -m research.evidence_archive \
  results/experiments/20261205_s3r_synthetic/manifest.json \
  --root results/experiments/20261205_s3r_synthetic
```

Sous PowerShell, définir les variables avec `$env:OPENBLAS_NUM_THREADS="1"`, etc., choisir des chemins temporaires locaux et exécuter les commandes sur une ligne. Pour peu de cœurs, `--jobs 1` réduit la concurrence ; les temps ne sont pas comparables d'une machine à l'autre. Les scores et empreintes d'états du replay sont comparés exactement dans le même environnement.

## Contenu des outils

`codecs.py` : générateur et encodeurs causaux. `run.py` : panels, ajustements TRAIN-only et métriques. `test_synthetic.py` : qualification et contrôles adversariaux de préfixe. `evidence.py` : intégrité des sorties, comparaison des replays et publication de la matrice. `sondes_mecanismes.py` et `sonde_complementarite.py` : reproduction des exemples construits de la note d'hypothèses, indépendamment du run complet.

`metrics.json.gz` est directement relisible par l'outil d'audit ou par la bibliothèque standard `gzip`. Les fichiers entraînés du pilote ne sont pas distribués ; états déterministes et prédictions sont reproductibles par empreinte. Les résultats ne valident pas un gain de prévision sur Bitcoin.
`sonde_copies.py` et `contrasts.py` ajoutent deux diagnostics post-hoc : effet algorithmique des copies et différences appariées directes.
