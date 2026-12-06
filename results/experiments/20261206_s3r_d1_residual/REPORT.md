# D1-23 · RESIDUAL : la correction par mots dégrade TWIN

[Protocole figé](https://github.com/goldaj/trame-chartist-research/blob/8ddd20840e6087ca644b343c49e5183f15b9da19/research/s3r_d1/PROTOCOL_23_RESIDUAL.md), [scores](metrics.json), [outil](../../../research/s3r_d1/residual.py). 1 826 clôtures cibles BTC/USD Bitstamp, 2017–21 ; aucune réserve ouverte.

| Bras | Précision équilibrée | Brier |
|---|---:|---:|
| additive | 54.52 % | 0.24774 |
| compass | 53.52 % | 0.24812 |
| constant | 50.00 % | 0.24883 |
| daily | 52.29 % | 0.24793 |
| global | 51.80 % | 0.24895 |
| linear | 52.40 % | 0.24823 |
| null64 | 51.18 % | 0.25291 |
| res512 | 49.91 % | 0.26053 |
| res64 | 50.14 % | 0.25625 |
| res8 | 51.52 % | 0.25036 |

Les 64 mots corrigent des erreurs prédites avec un vrai décalage temporel, mais font **50,14 % contre 54,52 %** pour TWIN additif (−4,38 points ; IC apparié mensuel 95 % : −7,40 à −1,51 points, descriptif). La correction constante seule tombe déjà à 51,80 % ; 8 et 512 mots ne rattrapent pas TWIN. La variante principale ne gagne qu'une année sur cinq face à TWIN. Ce test n'établit pas que tout enrichissement échoue ; il montre que les décalages estimés en début d'historique ne se transfèrent pas sur ces cinq plis avec ce code et ce seuil. Prochaine piste : changer de source de contexte ou de représentation, pas simplement augmenter la profondeur du vocabulaire.

CPU, NumPy 2.3.5, source SHA-256 `9aea4b2e9717020142424f99cedca5fdda284c00a9ea2f44b1455338d53cf5f8`. Les résidus de calibration sont calculés dans deux sous-blocs futurs du TRAIN avec embargo de 20 jours. Les étiquettes SCORE sont inaccessibles au fit et au calibrage. Causalité de l'encodage reprise de LEXICON/TWIN, invariance aux labels SCORE et retour au parent sur état inédit vérifiés. Deux exécutions donnent les mêmes agrégats et sorties privées octet pour octet. Rejouer avec `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.s3r_d1.residual --data input --out daily23`. Aucune prédiction individuelle publiée. Résultat exploratoire, aucun seuil atteint.
