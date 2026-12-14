# OeNB · Dix semaines communes, dix valeurs différentes

[Protocole](PROTOCOL.md) · [Code](check.py) · [Métriques](metrics.json)

Le [communiqué du 5 juin 2020](https://www.oenb.at/news-und-events/presse/presseaussendungen/2020/20200605.html) joint un [PDF officiel](https://www.oenb.at/dam/jcr%3A039951a5-dfea-4dec-b3b6-6360f1acfb1f/prognose_juni_2020.pdf#page=13) dont l’encadré sous le graphique 3 donne les semaines 12 à 21. Le [communiqué du 19 juin](https://www.oenb.at/Presse/Pressearchiv/2020/20200619.html) joint [le classeur KW24](https://www.oenb.at/dam/jcr%3Aedb85ae6-201e-4569-a4e1-404306d3a39f/daten_bip-indikator_kw24.xlsx), dont l’agrégat de PIB réel annuel est comparé aux mêmes dix semaines. Les deux pièces originales ont été téléchargées et épinglées.

À précision commune d'une décimale, **10/10 valeurs diffèrent**, dont huit révisions vers le bas et deux vers le haut, écart maximal 1,8 point. Aucun signe de niveau ne s’inverse, mais **1 des 9 variations hebdomadaires change de signe** : ne pas reconstituer le signal du 5 juin avec le classeur du 19. Cela qualifie deux éditions datées, pas le classeur KW21 du portail, ni une cadence régulière. Le 28 mai est la date de clôture éditoriale ; elle n’est pas admise comme première disponibilité du tableau. À défaut d’heure, appliquer un retard conservateur par date locale. Pas de BTC ni d’accès à la réserve, pas de signal prédictif validé.

Rejouer : `python check.py PDF_DU_5_JUIN XLSX_DU_19_JUIN` avec Poppler et openpyxl ; empreintes dans le code. Aucune valeur brute republiée.