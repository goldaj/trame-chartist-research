# Efficacité du chemin et équilibre des demi-fenêtres — J+1
Protocole 9121ae26c75eb0906b212f14d91509351bb66f0d. 390625 fixtures entières (invariances exactes), 48 ajustements, mêmes dates et classes pour tous les bras. Les log-rendements de marché sont en double ; aucune identité d'ordre revendiquée sur les limites d'arrondi.
 
| DEV | LAST | RANK | SIGN-EFF | EFF | RECENT | HALVES | ROT | LAG |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 2015 | 44.059 % | 54.246 % | 54.481 % | 53.029 % | 51.570 % | 55.044 % | 54.197 % | 50.108 % |
| 2016 | 53.068 % | 47.903 % | 53.342 % | 51.053 % | 49.002 % | 48.782 % | 55.302 % | 51.218 % |
| 2017 | 46.597 % | 48.951 % | 50.666 % | 51.867 % | 48.935 % | 54.755 % | 52.190 % | 52.083 % |
| 2018 | 55.632 % | 54.556 % | 51.331 % | 52.428 % | 49.545 % | 52.280 % | 51.879 % | 54.399 % |
| 2019 | 51.005 % | 57.937 % | 49.874 % | 55.256 % | 54.215 % | 52.452 % | 53.747 % | 53.498 % |
| 2020 | 57.362 % | 54.126 % | 53.952 % | 50.529 % | 52.771 % | 47.397 % | 52.141 % | 52.735 % |

**Conclusion.** HALVES2015 55,044 % contre LAST44,059, borne +5,496 pp, +40 prévisions nettes, mais ROT54,197 % est proche. 2017 HALVES54,755 vs46,597, borne+2,119 pp, +41 nettes. En 2020/21 HALVES47,397 % contre LAST57,362 %, 68 prévisions nettes perdues, borne −14,505 pp. Le témoin ROT52,141 % et LAG52,735 % font mieux. Le champ EFF seul 50,529 % perd par rapport au témoin simple des signes SIGN-EFF53,952 % ; RANK54,126 % reste au-dessous de LAST. 463/731 états HALVES vs ROT et 526/731 vs LAG ; malgré des coupes distinctes, aucun effet transporté. Ce diagnostic ne prouve pas l'absence de signal dans les amplitudes en général. Aucun 60 % confirmé, aucun retuning.
 
Agrégats par classe et NLL dans metrics.json. Reproduire `node run.js <préfixe CSV lignes 1–3654>` ; SHA source et FNV épinglés. Recherche historique personnelle non commerciale, aucune donnée brute, décision individuelle, ni poids publiés. TWIN gelé non apparié, réserve fermée.
