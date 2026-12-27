# Consensus des positions de clôture multi-actifs — J+1

Préenregistrement [`e809fedcd0c4556519b77a259b12192c7af8b4be`](https://github.com/goldaj/trame-chartist-research/commit/e809fedcd0c4556519b77a259b12192c7af8b4be). 56 ajustements, quatre cibles, deux fenêtres, sept bras. Seize archives Bitstamp 2018–21 vérifiées SHA-256, grilles UTC exactes, contrôle de consensus et changement d'unité PASS, deux exécutions identiques. Les seules données publiées ici sont les agrégats. 0 origines écartées pour support commun ; réserve fermée.

| Test | Actif | TRAIN | N | Consensus P/Q discordant | LAST | OWN-LOC | PEER-SIGN | PEER-LOC | LAG | PEER-BOTH | OWN-PEER-LOC |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 2019 | BTC | 362 | 365 | 74 | 51.005 | 51.854 | 51.005 | 51.005 | 51.005 | 50.607 | 55.642 |
| 2019 | ETH | 362 | 365 | 71 | 56.510 | 58.371 | 54.276 | 55.482 | 56.510 | 54.276 | 57.011 |
| 2019 | XRP | 362 | 365 | 69 | 58.100 | 58.100 | 58.937 | 60.158 | 58.100 | 59.970 | 60.158 |
| 2019 | LTC | 362 | 365 | 70 | 53.709 | 53.709 | 53.311 | 57.072 | 53.709 | 53.311 | 56.952 |
| 2020–21 | BTC | 727 | 731 | 144 | 57.362 | 57.025 | 57.362 | 58.434 | 53.566 | 58.263 | 57.463 |
| 2020–21 | ETH | 727 | 731 | 132 | 55.271 | 54.399 | 57.538 | 57.593 | 55.271 | 57.538 | 55.257 |
| 2020–21 | XRP | 727 | 731 | 130 | 56.684 | 56.684 | 57.538 | 55.282 | 56.684 | 56.362 | 55.715 |
| 2020–21 | LTC | 727 | 731 | 130 | 53.245 | 53.245 | 54.245 | 51.808 | 53.245 | 52.172 | 51.808 |

BA en %. Borne 5% appariée (pp), PEER-LOC et OWN-PEER-LOC :

| Test | Actif | PEER-LOC vs LAST | vs PEER-SIGN | vs LAG | OWN-PEER-LOC vs LAST | vs PEER-SIGN | vs LAG |
|---|---|---:|---:|---:|---:|---:|---:|
| 2019 | BTC | 0.000 | 0.000 | 0.000 | 2.007 | 2.007 | 2.007 |
| 2019 | ETH | -4.228 | -1.246 | -4.228 | -2.255 | 0.181 | -2.255 |
| 2019 | XRP | -0.002 | -1.750 | -0.002 | -0.002 | -1.750 | -0.002 |
| 2019 | LTC | 0.173 | 0.878 | 0.173 | 1.002 | 0.933 | 1.002 |
| 2020 | BTC | -0.477 | -0.477 | 1.696 | -1.510 | -1.510 | 1.017 |
| 2020 | ETH | 0.673 | -1.997 | 0.673 | -1.871 | -5.055 | -1.871 |
| 2020 | XRP | -3.629 | -4.600 | -3.629 | -3.583 | -4.244 | -3.583 |
| 2020 | LTC | -3.911 | -4.828 | -3.911 | -3.911 | -4.828 | -3.911 |

**Lecture BTC :** 2019 OWN-PEER-LOC 55,642 % contre LAST 51,005 %, borne +2,007 points contre les trois témoins, 57 décisions changées. En 2020/21, le même bras 57,463 %, borne −1,510 ; PEER-LOC seul 58,434 % contre 57,362 %, 70 décisions changées et borne −0,477 (contre retard +1,696). Ce n'est pas une réplication du bras 2019. Les signaux de consensus diffèrent sur 144/731 dates récentes, sans gain confirmé contre le meilleur témoin local.

ETH 2020/21 PEER-LOC 57,593 %, borne +0,673 contre LAST, mais PEER-SIGN 57,538 %, et borne −1,997 contre ce dernier : l'information spécifique de position n'est pas établie. LTC 2019 PEER-LOC bat les témoins, puis dégrade sur 2020/21. XRP 2019 atteint 60,158 % en brut, borne du delta vs LAST négative et contre PEER-SIGN négative ; cible alternative, aucun 60 % confirmé. Ce sont plusieurs comparaisons exploratoires, non corrigées pour multiplicité ; pas de sélection finale.

Aucune promotion. Reproduction : `python runner.py BTC_2018_19 BTC_2020_21 ETH_2018_19 ETH_2020_21 XRP_2018_21 LTC_2018_21`, dossiers contenant les archives annuelles hashées. Référence TWIN seulement descriptive. 
