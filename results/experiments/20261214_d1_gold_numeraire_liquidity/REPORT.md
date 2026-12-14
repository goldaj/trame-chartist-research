# D1 : la liquidité de PAXG ne sélectionne pas les bonnes corrections

Sur **407 mêmes jours** de septembre 2020 à décembre 2021, TWIN **56,843 %**. Le numéraire PAXG contredit le signe BTC/USDT sur **40 jours** (9,83 %). Le filtre de liquidité connaît la médiane des sept volumes précédents au moment de la décision, mais le jour UTC n'est pas le calendrier d'une séance de l'or spot.

| Déclenchement du numéraire | Jours activés | BA avec repli TWIN | Réparations / dommages |
|---|---:|---:|---:|
| Tous désaccords | 40 | **56,462 %** | 10 / 12 |
| Volume PAXG supérieur à sa médiane | 27 | 56,387 % | 6 / 8 |
| Volume à la médiane ou inférieur | 13 | 56,919 % | 4 / 4 |
| Jour source de week-end | 5 | 57,072 % | 1 / 0 |
| Jour source de semaine | 35 | 56,234 % | 9 / 12 |

Sur le même masque des 40 dates, suivre le signe BTC/USDT aurait donné **55,398 %**. PAXG fait moins mal sans battre TWIN. Les deux petites tranches qui semblent positives ne représentent respectivement aucune réparation nette et une seule réparation nette ; pas de choix de tranche après coup. En repli global, PAXG tous désaccords **54,436 %** contre TWIN **54,521 %**, plafond théorique sans aucun dommage **55,080 %**.

Précontrôle UTC (3 fixtures), 32 ZIP vérifiés, 5 lignes hors grille écartées par paire. La règle des huit fenêtres exclut 71 origines ; aucune interpolation et aucune prolongation fictive avant le début de PAXG. Rejeu `python replay.py ARCHIVES_BTC ARCHIVES_PAXG TWIN.npz` (NumPy) et empreintes dans [metrics.json](metrics.json). Pas de fit ni d’accès à la réserve.
