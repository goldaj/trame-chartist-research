# TRAME · comparaison CX1 et première grammaire sur BTC historique

[Protocole](PROTOCOL.md) · [Rapport](../../results/experiments/20261205_s3r_btc/REPORT.md) · [Matrice](../../results/experiments/20261205_s3r_btc/MATRIX.md).

Le rejeu reprend les **scénarios** de S3.1A, pas son ancienne période de développement. La cohorte BTC/USD spot Bitstamp s'arrête aux cibles 2021 incluses ; TRAIN précède 2020, MONITOR couvre 2020–2021 (déjà exploré). Aucune cible 2022–2026 calculée. Les 79 barres du pilote artificiel sont remplacées par le contexte commun de 20 barres de S3.1A.

## Reproduction locale

Python 3.12. Exécution de référence : PyTorch 2.10.0+cpu, NumPy 2.3.5, scikit-learn 1.8.0. Installer PyTorch CPU depuis sa source officielle et les autres dépendances dans un environnement isolé. Ne rien lancer via GitHub Actions. Choisir un chemin de cache hors du répertoire Git et ne jamais publier les fichiers bruts.

```sh
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
python -m unittest -v research.s3r_btc.test_contract
python -m research.s3r_btc.acquire --out /tmp/trame-btc-data
for i in D1 H1 M1; do python -m research.s3r_btc.panel "$i" --data /tmp/trame-btc-data --out "$i.npz"; done
python -m research.s3r_btc.run --smoke --jobs 3 --out /tmp/trame-btc-smoke
python -m research.s3r_btc.run --jobs 6 --out /tmp/trame-btc-private
python -m research.s3r_btc.summarize --private-run /tmp/trame-btc-private --out /tmp/trame-btc-public
python -m research.s3r_btc.replay_check /tmp/trame-btc-private/raw_aggregate.json
```

`acquire.py` reproduit le chargement : SHA Git et taille des dix gzip M1 et du fichier horaire épinglés dans le manifeste Bitstamp. Le D1 de référence a été lu par les lignes 1 à 3654 du fichier versionné ; l'outil refait exactement ce préfixe local. `panel.py` s'arrête avant de convertir les prix postérieurs à 2021. `run.py` n'effectue aucun accès réseau. `summarize.py` valide les groupes appariés et construit les agrégats, y compris les intervalles rééchantillonnés par mois. `private_predictions.npz` ne doit pas être publié ; il peut être reproduit en local à partir des sources épinglées.
