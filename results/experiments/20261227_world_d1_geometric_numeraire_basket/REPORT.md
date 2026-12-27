# Numéraire panier géométrique de trois pairs — J+1

Préenregistrement [`171703a638a595fec7d03133851e89b47e811add`](https://github.com/goldaj/trame-chartist-research/commit/171703a638a595fec7d03133851e89b47e811add). 56 ajustements avec cible USD inchangée et 8 cibles alternatives relatives, quatre actifs, deux périodes, seize archives Bitstamp natives SHA-256 vérifiées, fixture de quotient et changement de numéraire commun PASS. Deux sorties identiques. Réserve fermée.

| Test | Actif | N | Z ≠ signe USD | Z ≠ majorité rang | LAST | LAST-REL | REL-ONLY | LAST-MARKET | LAST-RANK | LAG | REL-MARKET |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 2019 | BTC | 365 | 174 | 29 | 51.005 | 51.005 | 49.476 | 51.005 | 49.573 | 49.609 | 51.005 |
| 2019 | ETH | 365 | 136 | 53 | 56.510 | 51.198 | 52.238 | 53.120 | 54.855 | 56.510 | 47.808 |
| 2019 | XRP | 365 | 167 | 27 | 58.100 | 58.100 | 47.685 | 58.861 | 51.078 | 58.100 | 58.861 |
| 2019 | LTC | 365 | 97 | 34 | 53.709 | 53.709 | 49.107 | 53.859 | 52.440 | 53.709 | 53.859 |
| 2020–21 | BTC | 731 | 400 | 63 | 57.362 | 57.362 | 45.356 | 57.362 | 57.950 | 54.807 | 57.362 |
| 2020–21 | ETH | 731 | 259 | 75 | 55.271 | 52.560 | 51.665 | 55.271 | 52.450 | 55.271 | 52.560 |
| 2020–21 | XRP | 731 | 295 | 56 | 56.684 | 56.684 | 50.984 | 57.615 | 56.684 | 56.684 | 57.615 |
| 2020–21 | LTC | 731 | 254 | 87 | 53.245 | 53.245 | 49.705 | 52.949 | 53.245 | 53.245 | 52.949 |

BA en %. Cible relative future distincte, non utilisée dans les fits USD :

| Test | Actif | Label USD/relatif différent | BA relatif LAST-REL % |
|---|---|---:|---:|
| 2019 | BTC | 174 | 50.115 |
| 2019 | ETH | 136 | 47.405 |
| 2019 | XRP | 167 | 47.910 |
| 2019 | LTC | 97 | 55.856 |
| 2020 | BTC | 399 | 48.272 |
| 2020 | ETH | 260 | 49.815 |
| 2020 | XRP | 296 | 49.684 |
| 2020 | LTC | 254 | 50.420 |

BTC 2020/21 : Z diffère du signe USD sur 400/731 origines et du rang majoritaire sur 63. Pourtant LAST-REL, LAST-MARKET et REL-MARKET reproduisent exactement LAST 57,362 %. REL-ONLY 45,356 % et LAG 54,807 % ; rang 57,950 % (gain brut, borne −2,593 pp). Le panier distingue la performance relative mais ne détermine pas mieux le prochain sens USD. Le modèle relatif ciblant le prochain rendement du BTC contre panier fait 48,272 % (la cible diffère sur 399/731 jours) ; ce n'est pas le même problème de prévision. LTC relatif 55,856 % en 2019, 50,420 % ensuite ; aucun gain transposable établi.

Les contrôles ont distingué une vraie information différente (400 divergences) du résultat décisionnel (zéro bascule pour le complément simple). L'égalité des actifs est traitée uniquement dans les états prévus. La construction n'est pas un panier à acheter/vendre. Reproduction `python runner.py BTC_2018_19 BTC_2020_21 ETH_2018_19 ETH_2020_21 XRP_2018_21 LTC_2018_21`. Origines communes sans volume manquant supplémentaire. TWIN descriptif. Aucun prix ou poids ajusté publié, aucune promotion.
