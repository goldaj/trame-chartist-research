# D1-821 · WORLDCPI

Le nouveau bloc représente l’**inflation des consommateurs**, à partir des [originaux BLS](https://www.bls.gov/bls/news-release/cpi.htm) déjà épinglés par CPILETTER. La valeur disponible est l’annonce initiale de la variation mensuelle CVS, avec le retard de sécurité de 90 minutes ajouté à l’heure officielle. Le jeton garde l’âge, l’accélération relative aux annonces précédentes et la fenêtre d’annonce ; une édition absente n’est jamais assimilée à zéro.

| Support du token monde | Dates avec inflation utilisable | Éditions CPI distinctes | Dates en fenêtre d’annonce |
|---|---:|---:|---:|
| TRAIN (2020–mars 2021 avant purge) | 122 | **4** | 6 |
| Évaluation (avril–décembre 2021) | 155 | **5** | 10 |

Les 122 dates d’apprentissage ne sont que quatre informations macro indépendantes au sens du nombre de communiqués. Le seuil fixé avant le test était de six éditions : **aucun modèle n’a été ajusté**, même si le nombre brut de dates dépassait 90. Le prochain essai peut utiliser la variation publiée sans exiger quatre mois calendaires d’historique contigu, puis comparer headline et accélération sur les dates communes. Cela doit rester un autre protocole, pas un abaissement du seuil après avoir vu le test. Aucune conclusion de prédiction du BTC, aucun changement de grammaire canonique. Le S&P 500 et M2 restent des blocs distincts à qualifier.

[Protocole préalable](PROTOCOL.md) · [Code](../../../research/token_grammar/worldcpi_d1_821.py) · [Métriques et empreintes](metrics.json). Deux répliques cohérentes. Données individuelles privées, réserve 2022–26 fermée.
```sh
PYTHONPATH="$PWD/deps:$PWD:$PWD/research/token_grammar" OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/worldcpi_d1_821.py /tmp/trame-worldcpi-d1
```
