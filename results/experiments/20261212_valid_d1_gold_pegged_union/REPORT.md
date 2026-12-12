# VALID — Les erreurs réparables diffèrent, mais on ne sait pas encore les reconnaître

[Protocole](PROTOCOL.md) 51a3651. Rejouer les trois pilotes comme dans leurs rapports, adapter les chemins dans `check.py` ; injection d'un collecteur en mémoire au score, aucun changement de fit ni sortie par date. Identité des 365 dates/labels/seuils et de TWIN vérifiée. Le choix oracle utilise l'étiquette future ; ce n'est pas une performance prédictive.

| Cohorte | TWIN | Trois principaux : bascules / réparations distinctes | Oracle 3 | Oracle 16 (témoins compris) |
|---|---:|---:|---:|---:|
| Pli 2021 complet, 365 j | 55,698 % | 116 / 45 | 68,014 % | 72,627 % |
| Intersection, 343 j | 56,053 % | 111 / 43 | 68,556 % | 73,451 % |

Sur 365 jours, les trois bras corrigent respectivement **9, 7 et 11** erreurs que les deux autres ne corrigent pas, en ordre or/compensation, fixing stablecoin, PAXG cadencé. Le total inclut 21 non-hausses et 24 hausses réparables ; 71 cas basculables où le repère a raison peuvent être abîmés. Les bras sans choix oracle ont tous perdu face à TWIN. À 60 %, il faudrait capter environ 35 % du gain brut avec zéro dégât et davantage sinon, sur un seul pli déjà exploré. Ne jamais calibrer le choix sur ces 365 jours puis annoncer sa performance ici. Prochain discriminant : retrouver du support antérieur et un observable d'origine qui reconnaît l'erreur sans multiplier les faux positifs. Réserve fermée.
