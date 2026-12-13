# WORLD : même date de marché, pas la même date de publication

**Question.** Pour un même jour observé, quelle fuite produirait une jointure à J+1 civil ? Un contre-exemple documentaire, Pâques 2021 ; pas de valeur extraite, pas de fit.

La [circulaire New York Fed du 3 mars](https://www.newyorkfed.org/markets/opolicy/operating_policy_210303a) exclut le SOFR du et pour le vendredi 2 avril. Elle identifie explicitement le lundi 5 avril comme publication des opérations du jeudi 1er avril. Le [rapport TARGET 2021](https://www.ecb.europa.eu/pub/pdf/targetar/ecb.targetar2021.en.pdf#page=13) confirme quatre jours consécutifs de fermeture et la réouverture le mardi 6. Selon la [règle €STR](https://www.ecb.europa.eu/stats/financial_markets_and_interest_rates/euro_short-term_rate/html/eurostr_overview.en.html), l'édition du 6 se rapporte au dernier jour TARGET2 ouvert, le 1er. Le calendrier du marché obligataire américain n'est pas le calendrier du SOFR ; la circulaire est prioritaire pour cette exception.

| Observé le 1er avril | Date officielle ou déduite | Heure nominale UTC | Avance erronée d’une règle J+1 civil à la même heure locale |
|---|---|---|---:|
| SOFR | Lundi 5 avril, avis daté | 12 h (08 h New York, EDT) | 72 h |
| €STR | Mardi 6 avril, déduit de TARGET2 | 06 h (08 h Francfort, heure d’été) | 96 h |

Les deux observations homologues sont nominalement séparées de **18 h** à leur publication. Avec les fenêtres de correction usuelles, le gel commun ne devrait pas précéder le 6 avril à **07 h UTC** (BCE 09 h locale ; [guide SOFR 2021](https://www.newyorkfed.org/medialibrary/microsites/arrc/files/2021/users-guide-to-sofr2021-update.pdf#page=5), 14 h 30 New York le 5). Heures déduites des règles, non journaux de réception ni confirmation d’une révision.

**Conséquence.** Un token publiable conserve deux horloges et deux âges. Si l’on contraint un calcul aux mêmes dates d’activité, sa disponibilité est le maximum des deux publications, jamais la date de référence, et le 5 la comparaison utilise deux jours d’activité différents ou reste manquante. Les deux séries sont des taux nominaux au jour le jour de marchés différents, pas une mesure de taux réel. Réserve fermée.