# SEP d'hiver : une heure de fuite possible en lisant l'HTML au pied de la lettre

[Protocole](PROTOCOL.md) · [Test des horloges](check.py). Les versions accessibles des projections donnent « EDT » alors que la Fed a annoncé les trois éditions à 14 h en heure normale de New York, soit **19:00 UTC**, et non 18:00.

| Édition | Version HTML accessible | Preuve indépendante de l’horloge |
|---|---|---|
| 2019-12-11 | [Tableau](https://www.federalreserve.gov/monetarypolicy/fomcprojtabl20191211.htm) | [PDF publié](https://www.federalreserve.gov/monetarypolicy/files/fomcprojtabl20191211.pdf#page=1) |
| 2020-12-16 | [Tableau](https://www.federalreserve.gov/monetarypolicy/fomcprojtabl20201216.htm) | [Communiqué spécifique aux projections](https://www.federalreserve.gov/newsevents/pressreleases/monetary20201216b.htm) |
| 2021-12-15 | [Tableau](https://www.federalreserve.gov/monetarypolicy/fomcprojtabl20211215.htm) | [PDF publié](https://www.federalreserve.gov/monetarypolicy/files/fomcprojtabl20211215.pdf#page=1) |

Une jointure naïve admettrait l'édition une origine trop tôt, **3 admissions H+1 prématurées sur 3 annonces**, ni changement du premier jour UTC admissible ni preuve d'effet sur la direction. Même décalage d'une origine si les deux variantes imposent une marge d'une heure ; ce sont des hypothèses déterministes et non des mesures de réception. L'âge serait également surestimé après admission si l'erreur était persistante.

Le balayage du snapshot public n'a trouvé **aucun consommateur identifié de ces trois pages SEP** via leur identifiant ou titre anglais, ni dans les formats de code/manifestes examinés. [FEDPULSE](../../../research/s3r_exotic/fedpulse.py) engendre les heures en America/New_York et lit des dates de réunion et une réaction prix, non les chiffres de projection ; [FEDDAY](../../../research/s3r_d1/fedday.py) hérite des dates et admet après la réaction. **Pas de bug démontré dans TRAME**, pas de score invalidé, pas de réécriture.

Le proxy de taux directeur réel de long terme vaut 2,5 % moins 2,0 % = **+0,50 % dans chaque édition** (différence de médianes marginales, non médiane des différences). Aucun signal de variation entre ces trois observations ; pas de test directionnel justifié sur ce sous-ensemble. Pour une future ingestion, joindre les éditions originales horodatées, ne pas utiliser la date de révision de la page, et conserver distincts projection de taux directeur, taux TIPS 10 ans et compensation de marché. Rejeu `python check.py`; aucune donnée ou cible BTC lue.