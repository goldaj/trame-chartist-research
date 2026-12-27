# Rythmes Walsh des pairs J+1

[Protocole](PROTOCOL.md) gelé au commit e7f919185c9bf343da0aedcadcbf0f84a317a58c. 56 ajustements, fixtures PASS 256 mots, 16 SHA, quatre cibles communes. BA en %.

| Cible/fenêtre | N | LAST | COUNT | PEER-HALF | PEER-ALT | PEER-CROSS | HALF-LAG | JOINT |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BTC 2019–2019 | 365 | 51.005 | 51.968 | 53.034 | 56.424 | 49.824 | 52.965 | 51.504 |
| ETH 2019–2019 | 365 | 56.510 | 53.396 | 54.924 | 50.221 | 57.687 | 55.972 | 59.518 |
| XRP 2019–2019 | 365 | 58.100 | 56.689 | 56.448 | 56.742 | 56.335 | 55.935 | 56.878 |
| LTC 2019–2019 | 365 | 53.709 | 53.724 | 52.327 | 54.009 | 50.038 | 50.338 | 52.200 |
| BTC 2020–2021 | 731 | 57.362 | 59.011 | 52.094 | 51.972 | 52.778 | 53.066 | 47.924 |
| ETH 2020–2021 | 731 | 55.271 | 55.506 | 53.821 | 54.357 | 53.931 | 52.495 | 51.293 |
| XRP 2020–2021 | 731 | 56.684 | 57.538 | 54.590 | 56.043 | 54.009 | 55.091 | 52.999 |
| LTC 2020–2021 | 731 | 53.245 | 51.533 | 50.067 | 54.102 | 52.012 | 53.669 | 49.203 |

BTC 2019 PEER-ALT 56,424 % vs LAST 51,005 % (borne +1,704 pp) et COUNT 51,968 % (borne +0,961 pp) : piste exploratoire locale, **pas de transport**, 51,972 % 2020/21 vs COUNT 59,011 %. ETH 2019 JOINT 59,518 %, mais borne vs LAST −2,172 pp et 51,293 % récemment. BTC HALF/ALT tokens diffèrent sur 598/731 jours récents. Aucun rythme ne démontre de gain sur les deux fenêtres. Le témoin COUNT reproduit le même historique, pas une validation indépendante. [Agrégats par classe](metrics.json), [code](run.py), pas de réserve ni de promotion. Lissage nominal masque une partie des contraintes structurelles possibles, ne pas retuner.
