# Grammaire d'effacement des boucles J+1

Protocole préalable [f1564db](https://github.com/goldaj/trame-chartist-research/commit/f1564dba9c412afe67bd41afc7634a63676adc30). 42 ajustements six fenêtres ; 65 536 chemins symboliques exhaustifs vérifient total = cycles + résidu et retournement du score total. Deux exécutions identiques. Flux d'états appris uniquement sur TRAIN, aucune interprétation thermodynamique. 

| Fenêtre | Bras | BA % | Borne basse Δ LAST pp | Changements | Réparations / dommages |
|---|---|---:|---:|---:|---:|
| 2015–2015 | LAST | 44.059 | 0.000 | 0 | 0/0 |
| 2015–2015 | MAG | 46.547 | -1.225 | 102 | 54/48 |
| 2015–2015 | TOTAL | 50.673 | 0.683 | 154 | 89/65 |
| 2015–2015 | CYCLE | 45.949 | -2.330 | 96 | 50/46 |
| 2015–2015 | RESIDUAL | 51.901 | 3.000 | 171 | 99/72 |
| 2015–2015 | CYCLE-COUNT | 44.341 | 0.000 | 1 | 1/0 |
| 2015–2015 | CYCLE-PERM | 46.571 | -1.248 | 61 | 36/25 |
| 2016–2016 | LAST | 53.068 | 0.000 | 0 | 0/0 |
| 2016–2016 | MAG | 45.632 | -11.940 | 170 | 68/102 |
| 2016–2016 | TOTAL | 50.531 | -7.545 | 148 | 73/75 |
| 2016–2016 | CYCLE | 51.795 | -7.560 | 232 | 109/123 |
| 2016–2016 | RESIDUAL | 48.874 | -10.591 | 244 | 117/127 |
| 2016–2016 | CYCLE-COUNT | 54.222 | -4.661 | 237 | 123/114 |
| 2016–2016 | CYCLE-PERM | 50.668 | -5.580 | 131 | 57/74 |
| 2017–2017 | LAST | 46.597 | 0.000 | 0 | 0/0 |
| 2017–2017 | MAG | 48.547 | -2.410 | 122 | 65/57 |
| 2017–2017 | TOTAL | 48.809 | -0.069 | 43 | 27/16 |
| 2017–2017 | CYCLE | 46.992 | -3.093 | 92 | 38/54 |
| 2017–2017 | RESIDUAL | 51.420 | -0.219 | 150 | 85/65 |
| 2017–2017 | CYCLE-COUNT | 46.225 | -3.668 | 83 | 33/50 |
| 2017–2017 | CYCLE-PERM | 48.670 | -1.130 | 69 | 39/30 |
| 2018–2018 | LAST | 55.632 | 0.000 | 0 | 0/0 |
| 2018–2018 | MAG | 54.040 | -5.120 | 152 | 73/79 |
| 2018–2018 | TOTAL | 51.137 | -8.228 | 113 | 49/64 |
| 2018–2018 | CYCLE | 47.626 | -13.683 | 175 | 73/102 |
| 2018–2018 | RESIDUAL | 49.207 | -11.979 | 137 | 57/80 |
| 2018–2018 | CYCLE-COUNT | 54.071 | -8.144 | 240 | 117/123 |
| 2018–2018 | CYCLE-PERM | 49.060 | -9.824 | 133 | 55/78 |
| 2019–2019 | LAST | 51.005 | 0.000 | 0 | 0/0 |
| 2019–2019 | MAG | 51.250 | -4.378 | 96 | 47/49 |
| 2019–2019 | TOTAL | 52.801 | -1.705 | 61 | 34/27 |
| 2019–2019 | CYCLE | 53.851 | -0.770 | 87 | 50/37 |
| 2019–2019 | RESIDUAL | 51.757 | -2.253 | 75 | 40/35 |
| 2019–2019 | CYCLE-COUNT | 50.158 | -8.652 | 229 | 113/116 |
| 2019–2019 | CYCLE-PERM | 51.439 | -1.772 | 47 | 25/22 |
| 2020–2021 | LAST | 57.362 | 0.000 | 0 | 0/0 |
| 2020–2021 | MAG | 54.111 | -5.561 | 151 | 57/94 |
| 2020–2021 | TOTAL | 56.164 | -3.482 | 67 | 30/37 |
| 2020–2021 | CYCLE | 50.899 | -10.301 | 283 | 123/160 |
| 2020–2021 | RESIDUAL | 53.507 | -6.536 | 180 | 77/103 |
| 2020–2021 | CYCLE-COUNT | 46.891 | -15.154 | 473 | 200/273 |
| 2020–2021 | CYCLE-PERM | 51.978 | -8.038 | 197 | 80/117 |

2020/21 : 4 jours sans cycle non trivial, 254 avec un, 473 avec au moins deux ; 359 scores de cycles non nuls. Le motif est fréquent mais non utile à la direction : CYCLE50,899 %, CYCLE-PERM51,978 %, RESIDUAL53,507 %, TOTAL56,164 %, MAG54,111 %, LAST57,362 %. Le décompte de cycles est nettement défavorable (46,891 %). TOTAL 2015 et RESIDUAL 2015 battent descriptivement LAST44,059 % (50,673 et51,901), mais ne se transportent pas. En 2019 CYCLE53,851 contre51,005, borne−0,770 point. La décomposition mathématique est vérifiée ; aucune preuve que les excursions révèlent de la direction additionnelle ; sur la période récente le témoin d'ordre permuté est devant CYCLE. Aucun nouveau seuil ou poids à optimiser sur ces dates. 

TWIN non apparié, réserve fermée, aucun 60 % confirmé. Reproduction Node.js `node runner.js <CSV borné>`. Aucun prix, poids, prévision par cas ni données Binance publiés.
