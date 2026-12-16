# FREE-WORD-H1: le mot réduit ne bat pas CUT

Deux suites de minute identiques en fréquences peuvent produire des mots réduits différents : `+1,+2,-1,-2` survit intégralement, `+1,-1,+2,-2` s'annule. La grammaire porte donc de l'ordre. Cela ne suffit pas pour prévoir le signe de l'heure suivante sur le BTC.

| Bras sur 17 520 heures 2020–21 | Précision équilibrée | Corrections / nouvelles erreurs face à CUT |
|---|---:|---:|
| CUT inchangé | **55,308 %** | 0 / 0 |
| Bag (fréquences seules) | 55,080 % | 78 / 122 |
| Mot réduit sur permutations | 55,137 % | 89 / 123 |
| Mot réduit dans l'ordre réel | **55,091 %** | 101 / 143 |

Dans l'ordre réel, le delta vs CUT vaut −0,217 point, avec quantiles bootstrap historiques 5e–95e de −0,355 à −0,087 point. L'écart reste négatif dans les deux années : 56,662 % contre 56,830 % en 2020 et 53,545 % contre 53,807 % en 2021. Pas d'amélioration du score probabiliste Brier (0,246268 contre 0,246232). Les 43 800 origines historiques reproduisent CUT à 55,714 % ; 3 contextes minute manquants conservent CUT et ne sont pas exclus. Ce lot n'ouvre pas la réserve 2022–26.

Le [protocole](PROTOCOL.md) précède le calcul. Rejeu CPU exact deux fois par `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python run.py <repertoire-prive-panel> <sortie-privee.npz>`. [Métriques](metrics.json), [code](run.py), empreinte publique des métriques 6069537042075085b728ae21cd65d52afedff9b3ebc3649e43e6de3bd5a28ee2 ; décisions et séries non publiées. Ce pilote écarte cette combinaison de règles et de décodeur sur ce lot, pas toute grammaire sensible à l'ordre.
