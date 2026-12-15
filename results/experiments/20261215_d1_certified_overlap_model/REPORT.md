# J+1 — Le chevauchement certain améliore la description, pas le score

| Direction équilibrée BTC/USD | 1er semestre 2021 | 2e semestre 2021 |
|---|---:|---:|
| TWIN | **56,95 %** | 54,48 % |
| Type détaillé d’origine | 52,89 % | **55,74 %** |
| Durées sans ordre | 55,19 % | 55,14 % |
| Chevauchement certain | 52,34 % | 54,20 % |
| Chevauchement avec marge d’une heure | 51,84 % | 55,22 % |

Le candidat certain perd **4,60 et 0,28 points** par rapport à TWIN (IC [−8,45 ; −0,49] et [−2,99 ; +2,07]). La version avec une heure de marge fait un peu mieux sur le second semestre mais reste sous la grammaire d’origine, et dégrade le premier. Aucune piste n’est retenue pour confirmation. Les **47 et 57** chevauchements certains (dont les cas déjà résolus par le type exact) tombent à **8 et 16** avec cette marge ; la couverture des sources reste inchangée (177 et 181 jours).

La comparaison conserve les 181/184 prévisions à chaque semestre, vérifie le témoin d’origine et ne change ni l’horloge ni le seuil TWIN. Ces catégories ne constituent pas une mesure de la durée intrahoraire et ne prédisent pas à elles seules la direction de BTC. Précontrôle UTC réussi, réserve fermée. Rejeu sous verrou D1, un fil : `PYTHONPATH=. python check.py base.py dossier_ETHBTC dossier_BTCUSDT`. [Protocole](PROTOCOL.md) · [Code](check.py) · [Agrégats et empreintes](metrics.json).
