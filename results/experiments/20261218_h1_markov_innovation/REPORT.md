# TRAME H+1 : innovation conditionnelle des transitions minute

**Pas de gain.** À dates identiques, le mot d'ordre un appris sur TRAIN atteint une BA de 54,763 %, contre CUT 55,308 %, statiques 54,898 % et témoin d'ordre permuté 54,770 %. Le contraste réel − CUT est −0,545 point, IC bloc UTC journalier 95 % [−0,817 ; −0,240]. Réel − statiques : −0,135 point [−0,250 ; −0,022]. Les transitions réelles et permutées donnent presque le même score global.

| Variante | 2020 | 2021 | Réparées / introduites contre CUT |
|---|---:|---:|---:|
| CUT | 56,830 % | 53,807 % | — |
| Statiques | 56,420 % | 53,397 % | 282 / 367 |
| Innovation réelle | 56,312 % | 53,238 % | 286 / 395 |
| Témoin permuté | 56,274 % | 53,290 % | 280 / 387 |

26 277 origines TRAIN et 17 520 MONITOR ; étiquettes reconstruites identiques. Ce résultat porte uniquement sur l'écart de vraisemblance entre l'ordre 1 et les fréquences marginales de cet alphabet, pas sur toute grammaire probabiliste. Aucun signal retenu, aucune retouche et réserve 2022–26 fermée.

Rejouer avec Python 3.12.16, NumPy 2.3.5, pandas 2.2.3, SciPy 1.17.0, scikit-learn 1.8.0 : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python run.py <archive-bitstamp> <exotic115.npz>`. [Protocole](PROTOCOL.md), [code](run.py), [résultats numériques](metrics.json). Empreintes avant calcul : protocole `e7e7cd527be1c8dbcd43987bb0f1d8fbe777a93855bbf5a72e6240419634ca8e`, code `27afc0a7d9dbf9b187212b75067d7fa8317a97c28534236a98f9dcfa2f88e5b9`. Pas de données ni prédictions par observation diffusées.
