# Horloge d'information causale J+1

[Protocole préalable](https://github.com/goldaj/trame-chartist-research/blob/09595fe1cb8da4ba7ddf256a6f4ca291f1cd0027/results/experiments/20261228_d1_information_clock_parser/PROTOCOL.md). Dictionnaire strictement calibré 2012 sur 364 paires puis figé. 256 fixtures, 2 048 préfixes, cas cap et non-flush ; dictionnaire uniforme à 0,5 reproduit exactement la coupe fixe4. 54 ajustements/rejeux sur six fenêtres, neuf bras ; origines communes à partir du 19 janvier 2013.

| Fenêtre | LAST | JOINT | FIXED | IID | REVERSE | Fermetures INFO/FIXED/IID/REVERSE |
|---|---:|---:|---:|---:|---:|---|
| 2015 | 44,059 % | 51,071 % | 51,053 % | 52,715 % | 46,352 % | 79/91/84/83 |
| 2016 | 53,068 % | 51,310 % | 53,828 % | 51,987 % | 51,126 % | 79/92/82/86 |
| 2017 | 46,597 % | 49,871 % | 48,119 % | 47,565 % | 47,246 % | 78/91/82/86 |
| 2018 | 55,632 % | 47,731 % | 50,399 % | 49,950 % | 51,452 % | 82/91/84/84 |
| 2019 | 51,005 % | 50,855 % | 51,751 % | 52,368 % | 49,893 % | 80/91/84/84 |
| 2020–21 | 57,362 % | 49,649 % | 50,440 % | 52,042 % | 51,748 % | 159/183/168/171 |

En 2020/21, INFO 159 fermetures contre FIXED183/IID168/REVERSE171, durée moyenne4,597 jours. JOINT diffère de FIXED dans 600/731 tokens, mais BA49,649 % contre LAST57,362 %, 53 bonnes réponses nettes perdues, borne −11,551 points. Le témoin sans contexte IID 52,042 %. INFO-LAG diffère du joint sur 159 origines, car l'âge recalculé ne varie que sur les jours de fermeture (les autres états sont inchangés). 
En 2015, JOINT51,071 % contre LAST44,059 % (borne +1,632 point) mais IID52,715 % meilleur descriptivement ; en 2017, NET53,634 % contre LAST46,597 %, sans transport ultérieur. Une frontière où le coût d'encodage augmente n'établit pas une nouvelle information sur la prochaine clôture. Le coût surprisal n'est pas un taux de compression complet du flux (code du dictionnaire non facturé). Ne pas retoucher les seuils sur ce lot. 

Aucun 60 % confirmé, pas de TWIN apparié, réserve fermée. [Code](run.js) · [Métriques](metrics.json), `node run.js <CSV tronqué lignes1–3654>` ; aucun prix, vecteur prédictif ou dictionnaire calibré publié.
