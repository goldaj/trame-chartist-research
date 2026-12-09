# H1-794 SWAPCLOCKJP · Neuf montants exacts, pas neuf horloges de publication

**9/9 opérations concordent** entre le registre Fed New York et les documents japonais, tant pour les montants que pour les dates et échéances. Sept journées d'adjudication après le passage au rythme quotidien (23–31 mars 2020). La part à 84 jours est de **49,88 %** sur ce lot japonais, contre **93,65 %** sur la première adjudication japonaise du 17 mars [audit précédent](../20261209_s3r_d1_swaptenor/REPORT.md). Les échéances à 84 jours ne sont proposées que deux jours dans la nouvelle tranche : 82,68 % du montant du 24, 76,20 % du 31. Le rythme quotidien ne s'applique qu'aux opérations à une semaine.

| Repère | Heure ou écart |
|---|---|
| Annonce d'appel selon calendrier | 10:40 JST / 01:40 UTC |
| Clôture des soumissions | 11:30 JST / 02:30 UTC |
| Publication du résultat selon calendrier | Vers 11:45 JST / 02:45 UTC |
| Première clôture H1 après une marge hypothétique d'une heure | 04:00 UTC, non adoptée |
| Horodatage registre Fed actuel | 09:00:00 sans fuseau attesté sur les neuf lignes |
| Règlement | 2 ou 4 jours calendaires après l'opération |

Le [calendrier du 21 mars](https://www.boj.or.jp/en/mopo/mpmdeci/mpr_2020/rel200321a.pdf) remplace la cadence hebdomadaire en lien avec [l'annonce du 20 mars](https://www.federalreserve.gov/newsevents/pressreleases/monetary20200320a.htm). Le [tableau officiel japonais, Box Chart 5](https://www.boj.or.jp/en/research/brp/mor/data/mor200825.pdf#page=20), porte les neuf opérations confirmées ; les montants issus de ce rapport rétrospectif prouvent le niveau, non la disponibilité en mars. Une remise en circulation de la base aujourd'hui n'est pas une capture de réception de l'époque. Zéro heure de première diffusion qualifiée, donc **pas de jointure H+1 ni de score BTC**.

[Requête bornée](https://markets.newyorkfed.org/api/fxs/usdollar/search.json?startDate=2020-03-23&endDate=2020-03-31&dateType=trade&counterparties=japan), 2 842 octets. L'empreinte secondaire est celle des lignes triées `[jour, durée, montant en millions USD, règlement, maturité]`, rapprochées manuellement aux deux sources BoJ et sérialisées sans espaces. Deux sorties identiques via `python research/token_grammar/swapclockjp_h1_794.py response.json`. SHA code `92845476111ad2d5987ecbd731cb901f1dd3233f7301a357579d4944b89d8aa5`. Aucun prix, aucun fit, aucune lecture de réserve.

[Protocole](PROTOCOL.md) · [Métriques et empreintes](metrics.json) · [Script](../../../research/token_grammar/swapclockjp_h1_794.py).
