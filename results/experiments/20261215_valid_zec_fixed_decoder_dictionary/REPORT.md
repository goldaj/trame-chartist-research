# VALID · ZEC : l’inversion provient de l’apprentissage, pas des seuls mots de test

Même ZEC/USDT au comptant, 365 jours 2021. Quatre combinaisons de périodes d’apprentissage et de seuils ont été reproduites. Pour chacune, on conserve maintenant exactement les coefficients, l’intercept et la mise à l’échelle appris, puis on change seulement l’encodage du lot de test. Toutes les prévisions sont identiques aux jours où le champ du token ne change pas.

| Train du décodeur | Dictionnaire au fit | Test seuil court | Test seuil long |
|---|---|---:|---:|
| Court | Court | 52,021 % | 52,210 % |
| Court | Long | 49,497 % | 49,804 % |
| Long | Court | 48,846 % | 48,598 % |
| Long | Long | 48,598 % | 48,351 % |

Avec le **même décodeur court appris sur les mots courts**, changer seulement les mots de test ne détruit pas les cinq corrections : trois décisions diffèrent du bras initial (deux réparations et une dégradation relativement à lui), le score monte de 0,189 point. En revanche, en conservant **le même encodage court du test** mais en réapprenant le décodeur court sur les mots longs, la baisse est de **2,524 points**. Neutraliser la contribution du mot dans la meilleure cellule ramène son score à 50,913 % ; ajouter cette contribution seule au modèle de rendements redonne les cinq corrections. La convention compte surtout parce qu’elle change ce que le modèle apprend, pas parce que les mots de 2021 changent de signe.

Audit postérieur sur le même lot, aucune réplication indépendante ni conclusion BTC. Rejouer `OPENBLAS_NUM_THREADS=1 python check.py chemin/world_zecusdt_spot_target/check.py répertoire-des-JSON`. Empreintes et agrégats seulement ; réserve fermée.
