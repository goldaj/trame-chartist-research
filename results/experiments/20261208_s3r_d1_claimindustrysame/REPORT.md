# D1-533 CLAIMINDUSTRYSAME — la collision du calendrier

[Protocole](PROTOCOL.md) · [Mesures](metrics.json) · [Outil](../../../research/token_grammar/claimindustrysame_d1.py) · [Premier semestre](../20261208_s3r_exotic_claimindustrygap/REPORT.md)

Les six paires hebdomadaire DOL / mensuelle G.17 prévues pour juillet–décembre 2019 sont vérifiées dans les éditions d'époque. Les semaines des demandes initiales et indemnisées se terminent respectivement cinq et douze jours avant le communiqué ; elles ne coïncident pas avec le mois de référence G.17.

| DOL | G.17 | Écart des entrées H1 | Écart des entrées J+1 |
|---|---|---:|---:|
| [2019-07-11](https://oui.doleta.gov/press/2019/071119.pdf#page=1) | [2019-07-16](https://www.federalreserve.gov/releases/g17/20190716/g17.pdf#page=1) | 121 h | 5 j |
| [2019-08-15](https://oui.doleta.gov/press/2019/081519.pdf#page=1) | [2019-08-15](https://www.federalreserve.gov/releases/g17/20190815/g17.pdf#page=1) | 1 h | 0 j |
| [2019-09-12](https://oui.doleta.gov/press/2019/091219.pdf#page=1) | [2019-09-17](https://www.federalreserve.gov/releases/g17/20190917/g17.pdf#page=1) | 121 h | 5 j |
| [2019-10-17](https://www.dol.gov/sites/dolgov/files/OPA/newsreleases/ui-claims/20191832.pdf#page=1) | [2019-10-17](https://www.federalreserve.gov/releases/g17/20191017/g17.pdf#page=1) | 1 h | 0 j |
| [2019-11-14](https://www.dol.gov/sites/dolgov/files/OPA/newsreleases/ui-claims/20192016.pdf#page=1) | [2019-11-15](https://www.federalreserve.gov/releases/g17/20191115/g17.pdf#page=1) | 25 h | 1 j |
| [2019-12-12](https://oui.doleta.gov/press/2019/121219.pdf#page=1) | [2019-12-17](https://www.federalreserve.gov/releases/g17/20191217/g17.pdf#page=1) | 121 h | 5 j |

**Deux collisions J+1** : le 15 août et le 17 octobre, le DOL est annoncé 45 minutes avant la Fed, et sa première heure admissible (14 h UTC après marge) précède celle de la Fed (15 h UTC). Les deux nouvelles sont déjà connues à la même première origine journalière, le minuit UTC suivant. Un token journalier peut conserver cette priorité par un champ explicite, mais un tri par seul jour UTC la perd. On n'attribue pas la réaction du jour à l'une des deux annonces. Les deux séries DOL ont des signes opposés dans quatre des six éditions, factuel et non prédictif.

En cumulant H1-617 et ce contrôle : 12 paires présélectionnées vérifiées, 2 collisions, 6 signes DOL opposés. Deux exécutions octet-identiques. Aucun modèle, aucune lecture de la réserve.
