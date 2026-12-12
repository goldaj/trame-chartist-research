# Les deux trous de quantiles SOFR sont des taux de contingence

[Protocole](PROTOCOL.md) · [Code](check.py). Les deux formats de la [Markets API](https://markets.newyorkfed.org/static/docs/markets-api.html) concordent : JSON `footnoteId: 2` et CSV `Footnote ID = 2`. Le champ existe par ligne **quand attribué** ; il n'apparaissait pas dans les cinq séances ordinaires de septembre 2019. Le drapeau de révision est vide et ne décrit donc pas la contingence. Sur les quatre séances voisines contrôlées, le taux et les quantiles sont numériques et la note est absente.

| Date de transaction | SOFR publié, quantiles | Première date de publication selon les sources/règles |
|---|---|---|
| 31 mai 2019 | 2,49 %, les quatre quantiles NA | 3 juin, explicitement documentée |
| 5 août 2021 | 0,05 %, les quatre quantiles NA | 6 août selon le calendrier usuel, heure exacte non vérifiée |

Le [compte rendu ARRC de juin 2019](https://www.newyorkfed.org/medialibrary/Microsites/arrc/files/2019/arrc_contingency_methodology.pdf#page=3) explique la rupture d'accès à une source le 3 juin au matin et le recours à la méthode de contingence, sans republication cet après-midi. Sans preuve du détail de l'incident d'août 2021, se limiter au code qui marque le recours à des données d'enquête ([notes de série](https://www.newyorkfed.org/markets/reference-rates/sofr/)). Le taux existe ; la forme de distribution manque délibérément. Forme manquante, taux issu d'enquête et absence de publication doivent rester trois états différents. L'imputation des queues via les séances voisines serait indéfendable.

SHA-256 CSV 2019 : `ef59c13449fe9c36231890076a9bf427157229475f3a1fa2124edcb53d58521f` ; CSV 2021 : `285c13a079fbfbcfc12967a801a9d864a6e6b88ffdf500fc793b2ccb85996ef8`. `python check.py <SOFR JSON épinglé par VALID> <cache CSV>`. Aucun score, aucune réserve.
