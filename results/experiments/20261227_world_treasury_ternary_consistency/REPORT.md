# Token ternaire cohérent — taux nominaux, réels et écart à 10 ans

Protocole préalable [af315ff](https://github.com/goldaj/trame-chartist-research/commit/af315ff9c03d06f3eaae0f161edfd18782d9f606). 38 XML Treasury SHA identiques au fonds antérieur, 4755 dates communes, marqueur vide exclu, 3 origines frontière de méthode exclues. **13 états réalisables sur 27** ; preuve par signe de ΔN−ΔR, énumérations [-2,2] et[-100,100] identiques. Toutes les valeurs historiques satisfont le support légal. Première exécution s'arrête sur import math manquant avant agrégation, correction purement locale ; deux suivantes identiques. 12 ajustements. Données rétrospectives, pas de premier reçu certifié, cible alternative uniquement.

| Fenêtre | Bras | Top1 joint % | NLL nats | Masse impossible % | BA hausse écart % | Borne gain NLL vs PRODUCT-WORLD | Borne Δ BA pp |
|---|---|---:|---:|---:|---:|---:|---:|
| 2015–2018 | PRODUCT-ROOT | 10.400 | 3.00467 | 33.243 | 50.000 | -0.00500 | -3.167 |
| 2015–2018 | PRODUCT-MASK | 10.400 | 2.60056 | 0.000 | 50.000 | 0.39911 | -3.167 |
| 2015–2018 | JOINT-ROOT | 18.600 | 2.38723 | 0.000 | 50.000 | 0.57809 | -3.167 |
| 2015–2018 | PRODUCT-WORLD | 10.700 | 3.00868 | 33.321 | 50.667 | 0.00000 | 0.000 |
| 2015–2018 | WORLD-MASK | 10.700 | 2.60329 | 0.000 | 50.042 | 0.40437 | -2.849 |
| 2015–2018 | JOINT-WORLD | 19.000 | 2.41871 | 0.000 | 50.667 | 0.54709 | 0.000 |
| 2019–2021 | PRODUCT-ROOT | 11.348 | 2.92613 | 34.056 | 50.000 | -0.00133 | -0.951 |
| 2019–2021 | PRODUCT-MASK | 11.348 | 2.50977 | 0.000 | 50.000 | 0.41504 | -0.951 |
| 2019–2021 | JOINT-ROOT | 17.891 | 2.41259 | 0.000 | 50.000 | 0.47889 | -0.951 |
| 2019–2021 | PRODUCT-WORLD | 10.948 | 2.93624 | 33.995 | 47.840 | 0.00000 | 0.000 |
| 2019–2021 | WORLD-MASK | 10.948 | 2.52067 | 0.000 | 48.451 | 0.41434 | -2.200 |
| 2019–2021 | JOINT-WORLD | 16.555 | 2.42601 | 0.000 | 47.840 | 0.46966 | 0.000 |

Le produit indépendant alloue un tiers de sa masse à des futurs mathématiquement impossibles (33,321 % puis33,995 % PRODUCT-WORLD), même si son top1 ne sort jamais du support. Normaliser sur les 13 états légaux améliore NLL de0,405 et0,416 nats sur les deux fenêtres, borne positive. La table JOINT-ROOT statique fait même mieux en NLL que JOINT-WORLD conditionnelle, et le top1 global reste faible (18–19 %). Le masque seul **ne change pas le top1** (ordre des probabilités légales conservé ici) ; il change cependant les marges, donc des directions. 2019–21 WORLD-MASK spread48,451 % vs PRODUCT-WORLD47,840 %, borne−2,200 points ; aucun gain de signe confirmé. JOINT-WORLD et PRODUCT-WORLD ont exactement les mêmes directions de l'écart sur les deux fenêtres, bien que leurs NLL jointes diffèrent. 

Le respect des contraintes algébriques est une bonne propriété de grammaire, pas une preuve de prévisibilité. Le taux nominal moins réel n'est pas une pure mesure des anticipations d'inflation. Ne pas injecter ces données dans BTC à la date d'observation sans preuve première disponibilité. Reproduction `python runner.py <XML nominal> <XML réel>`. Aucune réserve, prix, prévisions individuelles ni poids publiés ; aucune promotion BTC.
