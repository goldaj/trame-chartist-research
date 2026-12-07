# D1-325 ECBFORK — séparer l'annonce, le débit et l'enveloppe

[Protocole](PROTOCOL.md) · [Code](../../../research/token_grammar/ecbfork_d1.py) · [Agrégats et URL](metrics.json)

| Communiqué d'origine | Champ décodé |
|---|---|
| [7 mars 2019](https://www.ecb.europa.eu/press/pr/date/2019/html/ecb.mp190307~7d8a9d2665.en.html) | Dépôt inchangé à −0,40 %, mais annonce TLTRO-III : pas une décision vide. |
| [12 septembre 2019](https://www.ecb.europa.eu/press/pr/date/2019/html/ecb.mp190912~08de50b4d2.en.html) | Dépôt −10 pb à −0,50 % ; reprise APP à 20 Md€/mois prévue 50 jours plus tard. |
| [18 mars 2020](https://www.ecb.europa.eu/press/pr/date/2020/html/ecb.pr200318_1~3949d6f266.en.html) | Enveloppe initiale PEPP de 750 Md€, pas un rythme mensuel. |
| [4 juin 2020](https://www.ecb.europa.eu/press/pr/date/2020/html/ecb.mp200604~a307d3429c.en.html) | Hausse d'enveloppe PEPP de 600 Md€ vers 1 350 Md€, soit +80 % dans ce lot. |

Le [bulletin rétrospectif BCE](https://www.ecb.europa.eu/press/economic-bulletin/focus/2019/html/ecb.ebbox201908_03~d90c7a4cbe.en.html) confirme le passage effectif du taux de dépôt le 18 septembre, six jours après l'annonce. Il n'entre pas dans un token au 12 septembre. Les horloges restent distinctes : le pilote garde 00:00 UTC deux dates après la publication signalée. Aucune preuve de la minute de livraison, aucun fit et aucune réserve consultée. Étape suivante : établir un inventaire exhaustif décision par décision et garder des champs distincts pour taux, indications sur la politique future, financement et achats, avec témoins appariés par cadence. Le lot sélectionné ici ne prouve ni couverture ni signal.

Cinq récupérations bornées, fixtures erreur de date/unité, deux agrégats identiques. Source BCE dûment citée ; pas de HTML redistribué. Pour reproduire, `python research/token_grammar/ecbfork_d1.py urls`, conserver les réponses sous `daily325/private/{nom}.html`, puis `python research/token_grammar/ecbfork_d1.py daily325/metrics.json`.
