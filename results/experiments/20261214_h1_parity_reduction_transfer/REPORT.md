# Parité stricte H+1 : le découpage se transfère, pas le gain

| Variante | TRAIN long, 2020 | TRAIN long, 2021 | TRAIN 2020, 2021 |
|---|---:|---:|---:|
| CUT | 56,819 % | 53,813 % | 53,813 % |
| Parités strictes, signe de l’aire | 56,875 % | 53,472 % | 53,767 % |
| Front strict, déplacement net | 56,832 % | 53,813 % | 53,813 % |
| Parité simple | 56,876 % | 53,505 % | 53,778 % |
| Quatre mouvements | 56,855 % | 53,618 % | 53,632 % |

8 760 origines 2020 et 8 759 en 2021, TRAIN 26 205/8 753 origines avec couverture. La parité stricte ferme 7 263 fois en 2021 pour l’entraînement long, contre 8 738 pour la parité simple. Comparer les signes à mêmes fronts : aire et déplacement mènent à 186 décisions différentes après ajustement, mais l’aire ajoute 105 erreurs et en corrige 75 face à CUT. Borne unilatérale à 95 % du delta **−0,625 point**, et en 2020 la borne est aussi négative malgré un petit effet central. Aucun transfert justifiant une promotion.

[Protocole](PROTOCOL.md) · [Code](check.py) · [Mesures](metrics.json). `OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 timeout 60s python check.py KRAKEN_BTC_60 CUT_NPZ`. Fichiers pré-2022 et empreintes vérifiés par le script ; aucune réserve ouverte.