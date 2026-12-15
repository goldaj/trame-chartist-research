# GRAM · ZEC : changer le seuil de quantification suffit à inverser le gain du modèle court

Même ZEC/USDT au comptant, mêmes 365 jours 2021. La médiane absolue qui sépare les petites des grandes variations était 2,490 % en log avec 2019 seul, 2,796 % en log avec 2019–20. Changer ce seuil modifie au moins une lettre sur **95 dates**, le signe/état de boucle sur **16 dates** (47 activations → 53), mais n’inverse jamais un signe non nul en son opposé dans ce lot.

| Train du décodeur | Rendements seuls | Seuil de 2019 | Seuil de 2019–20 |
|---|---:|---:|---:|
| 2019 | 50,606 % | **52,021 %** (5/0) | 49,804 % (1/4) |
| 2019–20 | 49,766 % | 48,846 % (4/7) | 48,351 % (3/8) |

À train court fixé, le changement de seuil du token fait **−2,217 points**, IC95 hebdomadaire exploratoire [−3,648 ; −0,859]. À train long fixé, l’effet est −0,495 point, IC [−1,208 ; 0,000]. Les quatre branches ont été gelées avant test 2021, mais le contraste a été étudié après sélection du résultat initial. La cellule seuil long + décodeur court n’est pas une prévision qu’on aurait pu lancer en 2019 ; elle isole l’effet de convention au moment où les deux sont disponibles.

Au plus un changement par cellule vis-à-vis de son repère tombe sur une date où le signe du token a changé entre seuils. Ce constat est compatible avec un effet important de **l’apprentissage sous vocabulaire recodé**, pas seulement des symboles observés en 2021. Pour trancher la part du coefficient, on pourra geler le décodeur et ne changer que ses entrées. Aucun score BTC, aucune valeur individuelle ni réserve 2022–26.

Rejouer `OPENBLAS_NUM_THREADS=1 python check.py chemin/world_zecusdt_spot_target/check.py répertoire-des-JSON`. Les deux cellules historiques sont reproduites à l’identique ; chiffres agrégés dans metrics.json.
