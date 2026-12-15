# WORLD — GLD et or LBMA : les deux calendriers ne décrivent pas les mêmes séances

Croisement des calendriers officiels annoncés : [NYSE Arca Equities 2021](https://ir.theice.com/press/news-details/2020/NYSE-Group-Announces-2021-2022-and-2023-Holiday-and-Early-Closings-Calendar/default.aspx) et [enchères or LBMA AM/PM](https://www.ice.com/publicdocs/Gold_Holiday_Calendar_2021.pdf). Sur 261 jours lundi–vendredi, 252 séances GLD théoriques, 253 fenêtres AM et 251 PM ; intersections GLD/AM **247**, GLD/PM **246**.

- GLD ouvert mais pas d’enchère londonienne : 5 jours (5 avril, 3 mai, 30 août, 27–28 décembre). GLD ouvert avec AM mais sans PM : 31 décembre. Cela fait 6 dates GLD sans PM.
- LBMA AM possible et GLD fermé : 6 dates, dont le 24 décembre (AM seulement) et Thanksgiving américain, le 25 novembre (AM/PM prévus). Le 26 novembre, GLD clôture à **13 h New York, 18 h UTC**, trois heures avant l’horaire habituel ; ne pas prendre les options à 13 h 15 pour la clôture du fonds.
- La date de valeur, qui tient compte des jours fériés des deux pays, ne définit pas la disponibilité de l’enchère. Ne pas transformer une fermeture d’un côté en rendement nul ni étiqueter le vendredi 31 comme un PM neuf.

Les chiffres comptent des séances et enchères prévues, pas les réceptions, transactions ou niveaux effectivement vérifiés. Pour comparer une cible GLD et le bloc or, utiliser deux masques natifs et les mêmes jours dans les bras appariés ; conserver le cas AM comme champ distinct. Aucun score, aucune donnée internationale après 2021. [Protocole](PROTOCOL.md) · [Calcul](metrics.json).
