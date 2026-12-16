# J+1 — Le raidissement du 2–10 ans nominal ne dépasse pas durablement TWIN

| Direction équilibrée BTC | 2020, 366 j | 2021, 365 j |
|---|---:|---:|
| TWIN | 56,652 % | 55,698 % |
| Hausse du 10 ans et de la pente 2–10 ans | 58,265 % | 54,801 % |
| Même règle sur la séance précédente | 58,607 % | 53,985 % |
| Hausse du seul 10 ans | 57,791 % | 54,520 % |

La pente ajoute +0,474 et +0,281 point descriptifs face au simple niveau en hausse, mais ne bat pas le délai en 2020 ni TWIN en 2021. Écart vs TWIN +1,613 [−0,899 ; +4,155], puis −0,897 [−2,809 ; +1,087]. Candidat actif sur 124/149 dates, 16/9 corrections contre 11/12 nouvelles erreurs. Pas de nouvelle règle sélectionnée.

Archive nominale Treasury datée, admissibilité de trois à huit jours et exclusion des données après la rupture [du 6 décembre 2021](https://home.treasury.gov/policy-issues/treasury-borrowing/interest-rate-statistics/treasury-yield-curve-methodology), qui n’atteste pas l’heure historique de réception. Toutes les empreintes des trois exports sont vérifiées dans le code ; le support admissible couvre 366/343 origines, mais toutes les dates y compris les replis sont au dénominateur. Rejeu `PYTHONPATH=. python check.py pression.py racine_trame parent.py loader.py`, précontrôle UTC réussi. Aucun ordre ni accès à la réserve.
