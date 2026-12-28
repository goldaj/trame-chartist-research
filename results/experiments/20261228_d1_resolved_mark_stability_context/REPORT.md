# J+1 — contexte des marques résolues : transfert non confirmé

[Protocole avant score](https://github.com/goldaj/trame-chartist-research/blob/7ed40ef15eafee2473ccd916ba8b0fb04c833bb1/results/experiments/20261228_d1_resolved_mark_stability_context/PROTOCOL.md) · [Code](run.js) · [Agrégats](metrics.json)

66 évaluations, 2 500 fixtures d'invariance affine dont 840 distinction START/ARRIVE. Les marques concernent le mouvement **déjà clôturé**, aucune étiquette future en entrée. Série D1 Bitstamp limitée à 2021, TRAIN croissant, cibles communes. Comparaison exacte par décisions locales, pas par scores TWIN non appariés.

| DEV | TRAIN | N | LAST | START | ARRIVE | JOINT | COUNT | RICH | RICH-COUNT | LAG-JOINT | LAG-COUNT | RICH-LAG-COUNT | BODY |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 2015 | 1092 | 365 | 44,059 % | 45,670 % | 45,273 % | 44,473 % | 45,005 % | 47,065 % | 46,933 % | 47,896 % | 49,076 % | 50,359 % | 44,059 % |
| 2016 | 1457 | 366 | 53,068 % | 49,542 % | 52,967 % | 49,991 % | 48,654 % | 45,705 % | 50,165 % | 48,388 % | 51,941 % | 45,668 % | 52,592 % |
| 2017 | 1823 | 365 | 46,597 % | 48,868 % | 48,856 % | 50,436 % | 52,326 % | 46,832 % | 50,436 % | 47,137 % | 49,010 % | 47,076 % | 47,042 % |
| 2018 | 2188 | 365 | 55,632 % | 52,394 % | 48,329 % | 55,558 % | 54,930 % | 53,238 % | 56,633 % | 48,689 % | 51,018 % | 52,347 % | 55,632 % |
| 2019 | 2553 | 365 | 51,005 % | 51,602 % | 49,627 % | 53,216 % | 50,491 % | 49,564 % | 49,409 % | 51,593 % | 53,304 % | 52,868 % | 51,005 % |
| 2020–21 | 2918 | 731 | 57,362 % | 55,355 % | 55,854 % | 54,546 % | 55,563 % | 50,568 % | 55,242 % | 54,168 % | 53,616 % | 52,787 % | 57,362 % |

En 2020–21, les trois marques concordent avec la direction clôture dans 470/731 origines ; START/ARRIVE diffèrent 183 fois et masque courant/retardé 431 fois. JOINT modifie 139 décisions et perd 23 bonnes réponses nettes, borne appariée -5,444 %. COUNT 55,563 % contre LAST 57,362 %, −11 bonnes réponses nettes ; le modèle plus riche RICH-COUNT dépasse son propre RICH mais demeure sous LAST. Le témoin BODY reproduit exactement LAST en 2020–21.

En 2017, COUNT 52,326 % contre LAST 46,597 %, +23 réponses nettes, borne +2,385 points ; mais bornes face aux deux témoins retardés négatives et absence de transport. Les témoins retardés sont meilleurs en plusieurs périodes. La présence d'un désaccord réellement observé ne suffit donc pas à établir un signal transférable. Ne pas retuner ce lot.

Rejouer : `node run.js <CSV limité aux 3654 lignes>`. Le code vérifie l'empreinte du préfixe exclusivement. Aucun prix, signal individuel ni poids publié. Pas de réserve, pas de promotion.
