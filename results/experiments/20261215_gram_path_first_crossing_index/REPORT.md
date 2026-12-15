# GRAM · Un index restitue exactement le premier franchissement

Les cinq champs d'un bloc ne suffisent pas à dater un premier passage : [−1,−1,−1,−1,−1,−1,0,+1] et [−1,−1,−1,−1,−1,−1,+1,0] ont le même résumé, mais le premier rebond d’une unité arrive au pas 8 ou 7. Stocker les cinq champs **à chaque nœud d’un arbre** permet de sauter un bloc sûr et de descendre dans le bloc qui franchit. Aucun résumé à cheval sur le préfixe interrogé n'est consulté.

Sur 314 928 requêtes synthétiques, aucune réponse ne diffère du balayage brut. Index déjà construit : 765 294 consultations d’agrégat pour 1 087 200 pas balayés, environ **30 % de consultations en moins** au total; malgré cela, l'index visite plus d'unités que le balayage dans 96 876 requêtes (30,76 %). Les unités et coûts ne sont pas équivalents, et il faut construire 15 nœuds par chemin de huit pas. Cela motive un index réutilisé sur plusieurs découpes, pas une accélération garantie pour une seule lecture ni une hausse de précision BTC.

[Protocole](PROTOCOL.md) fixé à `cffebb60c849bfeaaed1a46f8c74c208cae85002`, [mesures](metrics.json), [code](check.py), rejeu `python check.py`. Aucun prix, fit ni réserve.